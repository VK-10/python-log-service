from dataclasses import dataclass

@dataclass
class ClassificationResult:
    label_id: str
    label: str
    confidence: float
    source: str
