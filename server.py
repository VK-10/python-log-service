from flask import Flask, request, jsonify
from processor import classify_with_bert
from processor import classify_with_llm
import threading

# Services-bert
bert_app = Flask("bert_service")

@bert_app.route("/classify", methods=["POST"])
def bert_classify():
    data = request.get_json(force=True)
    message = data.get("message", "")
    if not message:
        return jsonify({"error": "missing 'message' field in file"}), 400

    result = classify_with_bert(message)
    confidence = 1.0 if result.label != "Unclassified" else 0.0

    return jsonify({
        "label_id": result.label_id,
        "label": result.label,
        "source": result.source,
        "confidence": confidence})

@bert_app.route("/health")
def bert_health():
    return jsonify({"status": "healthy"})


# Service - LLM
llm_app = Flask("llm_service")

@llm_app.route("/classify", methods=["POST"])
# LLM_LABEL_MAP = {
#     "L2": Label.WORKFLOW_ERROR,
#     "L3": Label.DEPRECATION_WARNING,
#     "L4": Label.UNKNOWN,
# }
def llm_classify():
    data = request.get_json(force=True)
    message = data.get("message", "")
    if not message:
        return jsonify({"error": "missing 'message' field"}), 400
    result = classify_with_llm(message)
    return jsonify({
        "label_id": result.label_id,
        "label": result.label,
        "source": result.source,
        "confidence": result.confidence})

@llm_app.route("/health")
def llm_health():
    return jsonify({"status": "healthy"})


#Starting servers in threads
if __name__ == "__main__":
    bert_thread = threading.Thread(
        target=lambda: bert_app.run(host='0.0.0.0', port=5000), daemon=True

    )

    bert_thread.start()
    print("Bert service running on :5000")

    print("LLM service running on :50001")
    llm_app.run(host="0.0.0.0", port=5001)