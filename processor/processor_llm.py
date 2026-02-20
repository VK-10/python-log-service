from dotenv import load_dotenv
from groq import Groq
from enum import Enum

load_dotenv()

groq = Groq()



def classify_with_llm(log_message):
    prompt = f'''
    Classify the lof messages into one of these categories:
    (1) WOrkflow Error, (2) Depreceation Warning.
    If tou cant figure out a category, return "Unclassified".
    Only return thecategory name. No preamble.
    Lof message: {log_message}
    '''
    chat_completion = groq.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages = [
            {
                "role": "user",
                "content": prompt,

            }
        ]
    )

    return chat_completion.choices[0].message.content