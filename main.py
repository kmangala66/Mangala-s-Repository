import os
import logging
from dotenv import load_dotenv

from agents.csv_reader_agent import CSVReaderAgent
from utils.csv_writer import CSVWriter
from agents.feedback_classifier_agent import FeedbackClassifierAgent
from agents.bug_analysis_agent import BugAnalysisAgent
from agents.feature_extractor_agent import FeatureExtractorAgent
from agents.ticket_creator_agent import TicketCreatorAgent
from agents.quality_critic_agent import QualityCriticAgent
from langchain_groq import ChatGroq

# --------------------
# Environment Setup
# --------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("Missing GROQ_API_KEY in the environment variables.")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

# --------------------
# Logging Setup
# --------------------
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# --------------------
# Helper Functions
# --------------------
def extract_text(row):
    """
    Safely extract feedback text from a dataframe row.
    """
    if row["source_type"] == "app_review":
        text = row["review_text"]
    else:
        text = row["body"]

    if not isinstance(text, str):
        return ""

    return text.strip()


# --------------------
# Main Execution
# --------------------
if __name__ == "__main__":

    # ---- Initialize agents ----
    csv_reader = CSVReaderAgent(input_dir="data/input")
    csv_writer = CSVWriter()

    classifier = FeedbackClassifierAgent(llm=llm)
    bug_agent = BugAnalysisAgent()
    feature_agent = FeatureExtractorAgent()
    ticket_agent = TicketCreatorAgent()
    quality_agent = QualityCriticAgent()

    # ---- Load data ----
    feedback_df = csv_reader.load_all()

    feedback_df["predicted_category"] = None
    feedback_df["confidence"] = None

    # ---- Processing loop ----
    for idx, row in feedback_df.iterrows():

        text = extract_text(row)

        source_id = (
            row["review_id"]
            if row["source_type"] == "app_review"
            else row["email_id"]
        )

        # 1️⃣ Input validation
        if not text or len(text) < 10:
            category = "Invalid"
            confidence = 0.0

            csv_writer.write_log(
                source_id=source_id,
                category=category,
                confidence=confidence,
                ticket={
                    "status": "Rejected",
                    "review_notes": "Missing or insufficient feedback text"
                }
            )

            feedback_df.at[idx, "predicted_category"] = category
            feedback_df.at[idx, "confidence"] = confidence
            continue

        # 2️⃣ LLM classification
        category, confidence = classifier.classify(text)

        # 3️⃣ Rule-based bug override (hybrid safety net)
        bug_keywords = [
            "crash", "error", "login", "sign in",
            "not working", "fails", "failed",
            "unable", "stuck", "freeze"
        ]

        if category != "Bug":
            for kw in bug_keywords:
                if kw in text.lower():
                    category = "Bug"
                    confidence = max(confidence, 0.85)
                    break

        # 4️⃣ Analysis
        if category.lower().startswith("bug"):
            analysis = bug_agent.analyze(text)

        elif category.lower().startswith("feature"):
            analysis = feature_agent.extract(text)

        else:
            # Praise / Complaint / Spam → no ticket
            feedback_df.at[idx, "predicted_category"] = category
            feedback_df.at[idx, "confidence"] = confidence
            continue

        # 5️⃣ Ticket creation
        ticket = ticket_agent.create_ticket(
            source_id=source_id,
            category=category,
            confidence=confidence,
            analysis_result=analysis
         )

        # 6️⃣ Quality review
        reviewed_ticket = quality_agent.review(ticket)

        # 7️⃣ CSV output
        csv_writer.write_log(
            source_id=source_id,
            category=category,
            confidence=confidence,
            ticket=reviewed_ticket
        )

        if reviewed_ticket["status"] == "Approved":
            csv_writer.write_ticket(
                ticket=reviewed_ticket,
                source_id=source_id,
                
            )

        # 8️⃣ Update dataframe
        feedback_df.at[idx, "predicted_category"] = category
        feedback_df.at[idx, "confidence"] = confidence

    # ---- Final output preview ----
    print(feedback_df[["source_type", "predicted_category", "confidence"]])
    
    import pandas as pd

    expected_df = pd.read_csv("data/input/expected_classifications.csv")
    expected_df = expected_df.rename(columns={
    "category": "expected_category"
})

    def get_source_id(row):
        if row["source_type"] == "app_review":
            return row["review_id"]
        return row["email_id"]

    feedback_df["source_id"] = feedback_df.apply(get_source_id, axis=1)
    comparison_df = feedback_df.merge(
    expected_df,
    on="source_id",
    how="left",
    suffixes=("_pred", "_exp")
)
    valid_rows = comparison_df[
    comparison_df["expected_category"].notna()
]

overall_accuracy = (
    valid_rows["predicted_category"] == valid_rows["expected_category"]
).mean()

print(f"Overall Classification Accuracy: {overall_accuracy:.2%}")

per_category_accuracy = (
    valid_rows
    .groupby("expected_category")
    .apply(lambda x: (x["predicted_category"] == x["expected_category"]).mean())
)

print("\nPer-Category Accuracy:")
print(per_category_accuracy)

confusion = (
    valid_rows
    .groupby(["expected_category", "predicted_category"])
    .size()
    .reset_index(name="count")
)

confusion.to_csv(
    "data/output/confusion_summary.csv",
    index=False
)


print("\nConfusion Summary:")
print(confusion)
metrics_df = pd.DataFrame({
    "metric": ["overall_accuracy"],
    "value": [overall_accuracy]
})

metrics_df.to_csv("data/output/metrics.csv", index=False)
