class BugAnalysisAgent:
    def analyze(self, text):
        text_lower = text.lower()

        # Severity detection
        if "crash" in text_lower or "data loss" in text_lower:
            severity = "Critical"
        elif "login" in text_lower or "sign in" in text_lower:
            severity = "High"
        elif "slow" in text_lower or "sync" in text_lower:
            severity = "Medium"
        else:
            severity = "Low"

        # Platform detection
        platform = "Unknown"
        if "android" in text_lower:
            platform = "Android"
        elif "ios" in text_lower or "iphone" in text_lower:
            platform = "iOS"

        return {
            "severity": severity,
            "platform": platform,
            "technical_details": text
        }
