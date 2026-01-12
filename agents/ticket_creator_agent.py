class TicketCreatorAgent:
    def create_ticket(self, source_id, category, confidence, analysis_result):
        """
        source_id: review_id or email_id
        category: Bug / Feature Request
        analysis_result: output from BugAnalysisAgent or FeatureExtractorAgent
        confidence: value between 0 and 1
        """

        if category == "Bug":
            title = f"[BUG] {analysis_result['platform']} issue - {analysis_result['severity']}"
            priority = analysis_result["severity"]

        elif category == "Feature Request":
            title = f"[FEATURE] {analysis_result['feature']}"
            priority = analysis_result["impact"]

        else:
            return None

        return {
            "ticket_id": f"TICKET-{source_id}",
            "title": title,
            "category": category,
            "priority": priority,
            "confidence": confidence,
            "details": analysis_result,
            "status": "Created"
        }
