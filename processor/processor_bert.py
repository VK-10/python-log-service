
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
    message_embedding = transformer_model.encode(log_message)
    probabilitites = classifier_model.predict_proba([message_embedding])[0]
    
    if max(probabilitites) < 0.5:
        return "Unclassified"

    predicted_label = classifier_model.predict([message_embedding])[0]

    return predicted_label
    # return ClassificationResult(
    #     label = predicted_label,
    #     confidence = probabilitites,
    #     source="regex"
    # )
