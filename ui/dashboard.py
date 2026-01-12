from pathlib import Path
import streamlit as st
import pandas as pd
import subprocess

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Intelligent Feedback Analysis System",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🤖 Intelligent Feedback Analysis System")
st.subheader("Real Multi-Agent AI with Groq LLM")

st.markdown("""
### 5 Specialized Agents Working Together:
1. 🏷️ **Classifier Agent**
2. 🐞 **Bug Analysis Agent**
3. 💡 **Feature Analysis Agent**
4. 🎫 **Ticket Creator Agent**
5. ✅ **Quality Review Agent**
""")

# -----------------------------
# Tabs
# -----------------------------
tab_setup, tab_process, tab_logs, tab_data, tab_metrics = st.tabs(
    ["🛠️ Setup", "🚀 Process", "📜 Agent Logs", "📂 Data", "📊 Metrics"]
)

# -----------------------------
# Paths
# -----------------------------
ROOT = Path(__file__).resolve().parents[1]
DATA_OUT = ROOT / "data" / "output"
DATA_IN = ROOT / "data" / "input"
LOG_FILE = ROOT / "logs" / "app.log"
TICKETS_FILE = DATA_OUT / "generated_tickets.csv"
REVIEW_FILE = DATA_IN / "app_store_reviews.csv"
EMAIL_FILE = DATA_IN / "support_emails.csv"
CONFUSION_FILE = DATA_OUT / "confusion_summary.csv"


# -----------------------------
# 🛠️ SETUP TAB
# -----------------------------
with tab_setup:
    st.markdown("## 🔑 Environment Setup")

    # st.text_input(
    #     "GROQ_API_KEY",
    #     type="password",
    #     help="Loaded automatically from .env file"
    # )
    
    st.info("The GROQ_API_KEY is Loaded automatically from .env file")
    st.info("Ensure input CSV files are present in `data/input/`")

# -----------------------------
# 🚀 PROCESS TAB
# -----------------------------
with tab_process:
    st.markdown("## Process Feedback with Multi-Agent System")

    if st.button("🤖 Start Processing", use_container_width=True):
        with st.spinner("Agents are working..."):
            try:
                subprocess.run(
                    ["python", "main.py"],
                    check=True
                )
                st.success("✅ Done! Check generated_tickets.csv")
            except Exception as e:
                st.error("❌ Processing failed")
                st.exception(e)

    st.markdown("### 📊 Results")

    if TICKETS_FILE.exists():
        df = pd.read_csv(TICKETS_FILE)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Tickets", len(df))
        with col2:
            st.metric("🐞 Bugs", (df["category"] == "Bug").sum())
        with col3:
            st.metric("💡 Features", (df["category"] == "Feature Request").sum())

        st.success("✅ Multi-Agent Processing Complete!")
        
        st.markdown("## 📂 Created Tickets Details")
        if TICKETS_FILE.exists():
            df = pd.read_csv(TICKETS_FILE)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No data available. Run processing first.")

# -----------------------------
# 📜 AGENT LOGS TAB
# -----------------------------
with tab_logs:
    st.markdown("## 📜 Agent Execution Logs")

    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            st.text(f.read())
    else:
        st.warning("No logs found yet.")

# -----------------------------
# 📂 DATA TAB
# -----------------------------
with tab_data:
    st.markdown("## 📂 Sample Review Data")

    if REVIEW_FILE.exists():
        df = pd.read_csv(REVIEW_FILE)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No data available. Run processing first.")
        
    st.markdown("## 📂 Sample app store Data")

    if EMAIL_FILE.exists():
        df = pd.read_csv(EMAIL_FILE)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No data available. Run processing first.")

# -----------------------------
# 📊 METRICS TAB
# -----------------------------
with tab_metrics:
    st.markdown("## 📊 System Metrics & Insights")
    
    st.info("Confusion summary is created to analyze misclassification patterns between expected and predicted categories.")
    if CONFUSION_FILE.exists():
        confusion_df = pd.read_csv(CONFUSION_FILE)

        st.subheader("🔄 Classification Confusion Summary")
        st.dataframe(confusion_df, use_container_width=True)
    else:
        st.info("Confusion summary not available yet.")


    if not TICKETS_FILE.exists():
        st.info("Run processing first to generate metrics.")
    else:
        df = pd.read_csv(TICKETS_FILE)

        # Category Distribution
        st.subheader("📌 Ticket Category Distribution")
        st.bar_chart(df["category"].value_counts())

        # # Status Distribution
        # st.subheader("✅ Ticket Status Distribution")
        # st.bar_chart(df["status"].value_counts())

        # # Confidence Distribution
        # st.subheader("🎯 Confidence Score Distribution")
        # st.bar_chart(
        #     df["confidence"]
        #     .round(1)
        #     .value_counts()
        #     .sort_index()
        # )

        # # Bug-specific metrics
        # bug_df = df[df["category"] == "Bug"]
        # if not bug_df.empty:
        #     col1, col2 = st.columns(2)
        #     with col1:
        #         if "severity" in bug_df.columns:
        #             st.subheader("🐞 Bug Severity Breakdown")
        #             st.bar_chart(bug_df["severity"].value_counts())
        #             use_container_width=False
        #     with col2:
        #         if "platform" in bug_df.columns:
        #             st.subheader("📱 Platform-wise Bug Distribution")
        #             st.bar_chart(bug_df["platform"].value_counts())
        #             use_container_width=False
        
       

    st.success("📊 Metrics generated successfully")
