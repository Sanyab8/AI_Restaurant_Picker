from key import openapi_key
import os
os.environ['OPENAI_API_KEY'] = openapi_key
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
# print(llm.invoke("Give me a name for a Spanish restaurant").content)

prompt = PromptTemplate(
    input_variables=['name'],
    template="Give me a name for a {name} restaurant",
)