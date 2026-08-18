import os
import openAi_app as genai

from dotenv import load_dotenv

load_dotenv()
genai.client(api_key=os.getenv("OPENAI_API_KEY"))
