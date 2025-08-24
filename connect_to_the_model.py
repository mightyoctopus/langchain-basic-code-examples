import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4.1-mini"

user_prompt = "Hi there!"

chat_model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model=MODEL_NAME
)

result = chat_model.predict(user_prompt)
print(result)


