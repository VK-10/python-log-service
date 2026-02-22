from dotenv import load_dotenv
from groq import Groq
from enum import Enum

load_dotenv()

groq = Groq()

from data_models.classification import ClassificationResult

ALLOWED_LABELS = {
    "workflow error": {
        "label_id": "WORKFLOW_ERROR",
        "label": "Workflow Error"
    },
    "deprecation warning": {
        "label_id": "DEPRECATION_WARNING",
        "label": "Deprecation Warning"
    },
    "unclassified": {
        "label_id": "UNCLASSIFIED",
        "label": "Unclassified"
    }
}


def classify_with_llm(log_message):
    prompt = f"""
Classify the log message into exactly one of the following categories:
- Workflow Error
- Deprecation Warning
- Unclassified

Return ONLY the category name. No explanation.

Log message:
{log_message}
"""

    response = groq.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    raw_output = response.choices[0].message.content.strip().lower()

    # normalize
    label_info = ALLOWED_LABELS.get(raw_output, ALLOWED_LABELS["unclassified"])

    # heuristic confidence
    confidence = 0.85 if label_info["label_id"] != "UNCLASSIFIED" else 0.4

    return ClassificationResult(
        label_id=label_info["label_id"],
        label=label_info["label"],
        source="llm",
        confidence=confidence
    )