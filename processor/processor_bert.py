
from data_models.classification import ClassificationResult
from sentence_transformers import SentenceTransformer
from pathlib import Path
import joblib


# project_root/models/log_classifier_model.joblib
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "log_classifier_model.joblib"

transformer_model = SentenceTransformer('all-MiniLM-L6-v2')
classifier_model = joblib.load(MODEL_PATH)

def classify_with_bert(log_message):
    embedding = transformer_model.encode(log_message)

    probabilities = classifier_model.predict_proba([embedding])[0]
    class_labels = classifier_model.classes_

    # map label -> probability
    probs = dict(zip(class_labels, probabilities))

    # pick best label
    label_id = max(probs, key=probs.get)
    confidence = probs[label_id]

    # thresholding
    if confidence < 0.5:
        return ClassificationResult(
            label_id="UNCLASSIFIED",
            label="Unclassified",
            source="classifier",
            confidence=confidence
        )

    
    LABEL_NAME_MAP = {
        "AUTH_ERROR": "Authentication Error",
        "DB_ERROR": "Database Error",
        "BACKUP": "Backup Event",
        "INFO": "Informational Log"
    }

    return ClassificationResult(
        label_id=label_id,
        label=LABEL_NAME_MAP.get(label_id, label_id),
        source="classifier",
        confidence=confidence
    )
