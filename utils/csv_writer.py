import csv
import os

class CSVWriter:
    def __init__(self, output_dir="data/output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

        self.tickets_file = os.path.join(self.output_dir, "generated_tickets.csv")
        self.log_file = os.path.join(self.output_dir, "processing_log.csv")

        self._init_files()

    def _init_files(self):
        if not os.path.exists(self.tickets_file):
            with open(self.tickets_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "ticket_id", "source_id", "category","confidence",
                    "title", "priority", "status", "review_notes"
                ])

        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "source_id", "category", "confidence",
                    "ticket_status", "review_notes"
                ])

    def write_ticket(self, ticket, source_id):
        with open(self.tickets_file, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                ticket["ticket_id"],
                source_id,
                ticket["category"],
                ticket["confidence"],
                ticket["title"],
                ticket["priority"],
                ticket["status"],
                ticket["review_notes"]
            ])

    def write_log(self, source_id, category, confidence, ticket):
        with open(self.log_file, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                source_id,
                category,
                confidence,
                ticket["status"],
                ticket["review_notes"]
            ])
