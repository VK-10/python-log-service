# from classifier.regex import classify_with_regex
# from classifier.bert import classify_with_bert
# from classifier.llm import classify_with_llm

# def classify_log(log_message: str):
#     # 1. Regex
#     result = classify_with_regex(log_message)
#     if result:
#         return result

#     # 2. BERT
#     result = classify_with_bert(log_message)
#     if result.confidence >= 0.75:
#         return result

#     # 3. LLM
#     return classify_with_llm(log_message)

