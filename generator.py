from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question, context):

    prompt = f"""
    You are DigitalShield, an AI Digital Rights Assistant
    for Pakistani internet users.

    Answer the user's question using the information below.

    If the information is not available, say so clearly.

    Context:
    {context}

    User Question:
    {question}

    Give a simple, helpful and clear answer.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content