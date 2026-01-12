class QualityCriticAgent:
    def review(self, ticket):
        """
        Reviews a generated ticket for completeness and consistency.
        Approves or rejects the ticket.
        """

        required_fields = ["ticket_id", "title", "category", "priority", "details"]

        for field in required_fields:
            if field not in ticket or not ticket[field]:
                ticket["status"] = "Rejected"
                ticket["review_notes"] = f"Missing or empty field: {field}"
                return ticket

        # Basic sanity checks
        if ticket["category"] == "Bug":
            if "severity" not in ticket["details"]:
                ticket["status"] = "Rejected"
                ticket["review_notes"] = "Bug ticket missing severity"
                return ticket

        if ticket["category"] == "Feature Request":
            if "feature" not in ticket["details"]:
                ticket["status"] = "Rejected"
                ticket["review_notes"] = "Feature ticket missing feature name"
                return ticket

        ticket["status"] = "Approved"
        ticket["review_notes"] = "Ticket passed quality checks"

        return ticket
