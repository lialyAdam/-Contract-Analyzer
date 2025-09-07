import os
from openai import OpenAI
from dotenv import load_dotenv

# Load OpenAI API key from .env file
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def analyze_contract(text):
    prompt = f"""
    Read this contract and identify the following:
    1. Key clauses
    2. Potential risks
    3. Unfair or non-compliant clauses

    Contract: {text}
    """
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
