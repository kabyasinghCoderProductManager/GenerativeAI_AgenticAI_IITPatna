import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
genai.client(api_key=os.getenv("GEMINI_API_KEY"))

client = genai.Client()
interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Explain how AI works in a few words"
)

print(interaction.output_text)