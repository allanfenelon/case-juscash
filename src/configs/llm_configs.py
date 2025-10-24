import os

from dotenv import load_dotenv

load_dotenv()


LLM_SETTINGS = {
    "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY"),
    "MODEL": "gemini-2.5-flash",
    "TEMPERATURE": 0.2,
}
