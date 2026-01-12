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

# Load environment variables from .env file
load_dotenv()

# Get the GROQ_API_KEY from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("Missing GROQ_API_KEY in the environment variables.")



llm = ChatGroq(
    
     model="llama-3.1-8b-instant",
     temperature=0
 )


# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# if not GROQ_API_KEY:
#     raise ValueError("Missing GROQ_API_KEY in .env")

# --------------------
# Logging Setup
# --------------------
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# --------------------
# Main Execution
# --------------------
if __name__ == "__main__":
    csv_reader = CSVReaderAgent(input_dir="data/input")
    feedback_df = csv_reader.load_all()

    print(feedback_df.head())
    
csv_writer = CSVWriter()    
classifier = FeedbackClassifierAgent(llm=llm)
bug_agent = BugAnalysisAgent()
feature_agent = FeatureExtractorAgent()
ticket_agent = TicketCreatorAgent()
quality_agent = QualityCriticAgent()


def extract_text(row):
    if row["source_type"] == "app_review":
        text = row["review_text"]
    else:
        text = row["body"]

    # Handle NaN or non-string values safely
    if not isinstance(text, str):
        return ""
    if not text or len(text) < 10:
        category = "Invalid"
        confidence = 0.0
    else:
        category, confidence = classifier.classify(text)
    return text.strip()

feedback_df["predicted_category"] = None
feedback_df["confidence"] = None

for idx, row in feedback_df.iterrows():
    text = extract_text(row)
    if not text or len(text) < 10:
        category = "Invalid"
        confidence = 0.0
    else:
        category, confidence = classifier.classify(text)
    
    
    
    if row["source_type"] == "app_review":
        source_id = row["review_id"]
    else:
        source_id = row["email_id"]

    if category.lower().startswith("bug"):
        analysis = bug_agent.analyze(text)

    elif category.lower().startswith("feature"):
        analysis = feature_agent.extract(text)

    else:
        continue

    ticket = ticket_agent.create_ticket(
        source_id=source_id,
        category=category,
        confidence=confidence,
        analysis_result=analysis
    )

    reviewed_ticket = quality_agent.review(ticket)

    csv_writer.write_log(
        source_id=source_id,
        category=category,
        confidence=confidence,
        ticket=reviewed_ticket
    )

    if reviewed_ticket["status"] == "Approved":
        csv_writer.write_ticket(
            ticket=reviewed_ticket,
            source_id=source_id
        )


    feedback_df.at[idx, "predicted_category"] = category
    feedback_df.at[idx, "confidence"] = confidence

#     source_id = row.get("review_id") or row.get("email_id")
    
#     if category == "Bug":
#         bug_result = bug_agent.analyze(text)
#         ticket = ticket_agent.create_ticket(
#             source_id=source_id,
#             category=category,
#             analysis_result=bug_result
#         )

#         print("----- TICKET CREATED (BUG) -----")
#         print(ticket)
#     elif category == "Feature Request":
#         feature_result = feature_agent.extract(text)
#         ticket = ticket_agent.create_ticket(
#             source_id=source_id,
#             category=category,
#             analysis_result=feature_result
#         )

#         print("----- TICKET CREATED (FEATURE) -----")
#         print(ticket)


#     if category == "Bug":
#         bug_result = bug_agent.analyze(text)

#         print("----- BUG ANALYSIS -----")
#         print("Text:", text)
#         print("Severity:", bug_result["severity"])
#         print("Platform:", bug_result["platform"])
        
#     elif category == "Feature Request":
#         feature_result = feature_agent.extract(text)

#         print("----- FEATURE EXTRACTION -----")
#         print("Text:", text)
#         print("Feature:", feature_result["feature"])
#         print("Impact:", feature_result["impact"])
        
#     if category == "Bug":
#         bug_result = bug_agent.analyze(text)
#         ticket = ticket_agent.create_ticket(
#         source_id=source_id,
#         category=category,
#         analysis_result=bug_result
#     )

#     elif category == "Feature Request":
#         feature_result = feature_agent.extract(text)
#         ticket = ticket_agent.create_ticket(
#         source_id=source_id,
#         category=category,
#         analysis_result=feature_result
#     )

#     reviewed_ticket = quality_agent.review(ticket)

#     print("----- FINAL TICKET -----")
#     print("Ticket ID:", reviewed_ticket["ticket_id"])
#     print("Title:", reviewed_ticket["title"])
#     print("Status:", reviewed_ticket["status"])
#     print("Review Notes:", reviewed_ticket["review_notes"])
    
#     reviewed_ticket = quality_agent.review(ticket)

# # Write processing log (ALL tickets)
# csv_writer.write_log(
#     source_id=source_id,
#     category=category,
#     confidence=confidence,
#     ticket=reviewed_ticket
# )

# # Write only APPROVED tickets
# if reviewed_ticket["status"] == "Approved":
#     csv_writer.write_ticket(
#         ticket=reviewed_ticket,
#         source_id=source_id
#     )


print(feedback_df[["email_id", "source_type", "predicted_category", "confidence"]])
print(feedback_df)



