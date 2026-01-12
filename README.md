#🤖 Agentic Feedback Analysis System  

##📌 Problem Statement  
Organizations receive large volumes of unstructured user feedback from app reviews and emails. Manual triaging is inefficient and inconsistent.  

##🎯 Objective  
To design an agentic AI system that automatically classifies feedback, analyzes actionable items, generates tickets, validates quality, and presents insights through a dashboard.  
________________________________________
##🧠 Solution Overview  
The system uses multiple specialized agents working in a pipeline to process feedback end-to-end, combining LLM intelligence with rule-based safeguards for reliability.
________________________________________
##🏗 Architecture  
CSV Inputs  
 → Classifier Agent (LLM + Rules)  
 → Bug / Feature Agents  
 → Ticket Creator Agent  
 → Quality Critic Agent  
 → CSV Outputs & Metrics  
 → Streamlit Dashboard  
________________________________________
##🤝 Agents Used  
•	Classifier Agent – Categorizes feedback with confidence  
•	Bug Analysis Agent – Extracts severity and platform  
•	Feature Extractor Agent – Identifies feature and impact  
•	Ticket Creator Agent – Generates structured tickets  
•	Quality Critic Agent – Approves or rejects tickets  
________________________________________
##📊 Outputs  
Generated under data/output/   
•	generated_tickets.csv  
•	processing_log.csv  
•	metrics.csv  
•	confusion_summary.csv  
Each ticket includes category, confidence, status, and analysis details.  
________________________________________
##📈 Evaluation  
•	Overall accuracy  
•	Per-category accuracy  
•	Confusion summary (expected vs predicted categories)  
________________________________________
##🖥 Dashboard  
A Streamlit dashboard provides:       
1.	Setup tab: shows required setup
2.	Process Tab : To process the feedback from different sources and displays table showing tickets created.  
3.	Logs Tab : Displays the app logs  
4.	Data Tab : Displays the data that is being processed by mutiple agents.  
5.	Metrics Tab : Shows metrics.  
________________________________________
##⚙️ Tech Stack  
Python, Pandas, Streamlit, Groq LLM (LLaMA 3.1), LangChain, dotenv  
________________________________________
##🚀 How to Run   
pip install -r requirements.txt  
python main.py  
python -m streamlit run ui/dashboard.py  
________________________________________
##🎓 Capstone Highlights  
•	Agentic AI architecture  
•	Hybrid LLM + rule-based design  
•	End-to-end automation  
•	Explainable evaluation metrics  
•	Production-style separation of logic and UI  

