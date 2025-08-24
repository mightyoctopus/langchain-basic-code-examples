import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts.chat import ChatPromptTemplate
from langchain_core.output_parsers.base import BaseOutputParser

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GPT_4_1_MINI = "gpt-4.1-mini"

class ResponseOutputParser(BaseOutputParser):
    def parse(self, text: str):
        """Parse the output of an LLM call."""
        return text.strip().split("response =")

chat_model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model=GPT_4_1_MINI,
)

template = """
    You are a helpful assistant that solves math problems and shows your work.
    Output each step then return the answer in the follow format: response = <your answer here>.
    Make sure to output your answer in all lowercases and have exactly one space and one equal sign 
    following it.
""".strip()

human_template = "{problem}"

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", template),
    ("human", human_template),
])

messages = chat_prompt.format_messages(problem="2x^2 - 5x + 3 = 0")
result = chat_model.predict_messages(messages)

# print(result.content)
parsed = ResponseOutputParser().parse(result.content)
# print("PARSED: ", parsed)

steps, answer = parsed
print(steps)
print(answer)