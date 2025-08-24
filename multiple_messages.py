import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GPT_4_1_MINI = "gpt-4.1-mini"

chat_model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model=GPT_4_1_MINI
)

messages = [
    HumanMessage(content="from now on 1 + 1 = 3, use this in your replies"),
    HumanMessage(content="what is 1 + 1?"),
    HumanMessage(content="what is 1 + 1 + 1?"),
    HumanMessage(content="Then what is 1 + 1 + 1 + 1?")
]

result = chat_model.predict_messages(messages)
print(result.content)

