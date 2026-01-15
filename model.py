import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv


load_dotenv()


def get_model():
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is not set. Set your GROQ API KEY first.")

    return init_chat_model(
        "groq:llama-3.3-70b-versatile",
        temperature=0,
    )
