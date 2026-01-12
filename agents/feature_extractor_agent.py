class FeatureExtractorAgent:
    def extract(self, text):
        text_lower = text.lower()

        # Feature detection
        feature = "General Improvement"
        if "dark mode" in text_lower:
            feature = "Dark Mode"
        elif "export" in text_lower:
            feature = "Data Export"
        elif "notification" in text_lower:
            feature = "Notifications"
        elif "offline" in text_lower:
            feature = "Offline Mode"

        # Impact detection
        if "please add" in text_lower or "need" in text_lower or "missing" in text_lower:
            impact = "High"
        elif "would like" in text_lower or "suggest" in text_lower:
            impact = "Medium"
        else:
            impact = "Low"

        return {
            "feature": feature,
            "impact": impact,
            "raw_text": text
        }
