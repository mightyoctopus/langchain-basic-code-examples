import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts.chat import ChatPromptTemplate

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GPT_4_1_MINI = "gpt-4.1-mini"

chat_model = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    model=GPT_4_1_MINI,
)

sys_msg = """
    You are a helpful assistant that translates {input_lang} to
    {output_lang}.
""".strip()

user_prompt = "{text}"

conversation = ChatPromptTemplate.from_messages([
    ("system", sys_msg),
    ("human", user_prompt),
])

### keyword arguments to use for filling in template variables
### in all the template messages in this chat template.
messages = conversation.format_messages(
    input_lang="English",
    output_lang="Korean",
    text="I love programming."
)

result = chat_model.predict_messages(messages)
print(result.content)











