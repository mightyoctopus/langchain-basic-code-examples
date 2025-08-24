import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts.chat import ChatPromptTemplate
from langchain_core.output_parsers.base import BaseOutputParser

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GPT_4_1_MINI = "gpt-4.1-mini"

chat_model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model=GPT_4_1_MINI
)

class CommaSeparatedListOutputParser(BaseOutputParser):
    def parse(self, text: str):
        return text.strip().split(", ")

template = """
    You are a helpful assistant that creates comma separated lists.
    Only return a comma separated list, and nothing more. 
""".strip()
human_template = "{text}"

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", template),
    ("human", human_template)
])

chain = chat_prompt | chat_model | CommaSeparatedListOutputParser()
result = chain.invoke({"text": "colors"})

print(result)

















