import pandas as pd
import logging
from typing import Dict

class CSVReaderAgent:
    """
    Agent responsible for reading and validating input CSV files.
    """

    def __init__(self, input_dir: str):
        self.input_dir = input_dir
        self.logger = logging.getLogger(self.__class__.__name__)

    def read_app_reviews(self) -> pd.DataFrame:
        path = f"{self.input_dir}/app_store_reviews.csv"
        try:
            df = pd.read_csv(path)
            df["source_type"] = "app_review"
            self.logger.info(f"Loaded {len(df)} app store reviews")
            return df
        except Exception as e:
            self.logger.error(f"Failed to read app store reviews: {e}")
            raise

    def read_support_emails(self) -> pd.DataFrame:
        path = f"{self.input_dir}/support_emails.csv"
        try:
            df = pd.read_csv(path)
            df["source_type"] = "support_email"
            self.logger.info(f"Loaded {len(df)} support emails")
            return df
        except Exception as e:
            self.logger.error(f"Failed to read support emails: {e}")
            raise

    def load_all(self) -> pd.DataFrame:
        """
        Loads all feedback sources into a unified dataframe.
        """
        reviews_df = self.read_app_reviews()
        emails_df = self.read_support_emails()

        unified_df = pd.concat([reviews_df, emails_df], ignore_index=True)
        self.logger.info(f"Unified feedback count: {len(unified_df)}")

        return unified_df
