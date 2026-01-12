The expected_classifications.csv file serves as ground truth for validating
the accuracy of the feedback classification and ticket generation pipeline.
It enables automated quality checks, performance metrics, and traceability
from raw user feedback to final structured tickets.

Step 2A: CSV Reader Agent

This agent is responsible for:

Reading multiple CSV files

Standardizing them

Adding metadata for traceability

Handling errors cleanly

This directly maps to the “CSV Reader Agent” in the capstone.

Step 2B: Feedback Classifier Agent
🎯 Responsibility (from capstone)

Categorizes feedback using NLP
Categories:

Bug

Feature Request

Praise

Complaint

Spam

We will also generate a confidence score.