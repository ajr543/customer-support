import os
from dotenv import load_dotenv
from langchain.chat_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

vertex_model = os.getenv("GOOGLE_VERTEX_MODEL")
cloud_project = os.getenv("GOOGLE_CLOUD_PROJECT")


def get_llm() -> BaseChatModel:
    llm = ChatGoogleGenerativeAI(model=vertex_model, project=cloud_project)
    return llm