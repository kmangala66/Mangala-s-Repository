import logging
from typing import Tuple


class FeedbackClassifierAgent:
    """
    Agent responsible for classifying user feedback into categories.
    Compatible with Python 3.14 (no LangChain dependency).
    """

    def __init__(self, llm):
        """
        llm: Any object with an `invoke(prompt: str) -> str` method
        """
        self.llm = llm
        self.logger = logging.getLogger(self.__class__.__name__)

    def _build_prompt(self, feedback_text: str) -> str:
        return f"""
You are an expert product analyst.

Classify the following user feedback into ONE of these categories:
- Bug
- Feature Request
- Praise
- Complaint
- Spam
- Invalid

Also provide a confidence score between 0 and 1.

Feedback:
"{feedback_text}"

Respond strictly in this format:
Category: <category>
Confidence: <confidence>
"""

    def classify(self, feedback_text: str) -> Tuple[str, float]:
        try:
            prompt = self._build_prompt(feedback_text)

            response = self.llm.invoke(prompt)

            # LangChain-safe extraction
            text = response.content if hasattr(response, "content") else str(response)

            category = "Unknown"
            confidence = 0.0

            for line in text.splitlines():
                if line.lower().startswith("category"):
                    category = line.split(":", 1)[1].strip()
                elif line.lower().startswith("confidence"):
                    confidence = float(line.split(":", 1)[1].strip())

            self.logger.info(
            f"Classified feedback as {category} (confidence={confidence})"
            )

            return category, confidence

        except Exception as e:
            self.logger.error(f"Classification failed: {e}")
            return "Unknown", 0.0
        