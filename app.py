import streamlit as st
from key import openapi_key
import os
os.environ['OPENAI_API_KEY'] = openapi_key
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model='gpt-4o-mini', temperature=0.6)

name_prompt = PromptTemplate.from_template(
    "Suggest one fancy name for a {cuisine} restaurant. Return only the name."
)

items_prompt = PromptTemplate.from_template(
    "Suggest menu items for {restaurant_name}. Comma separated."
)

name_chain = name_prompt | llm | StrOutputParser()
items_chain = items_prompt | llm | StrOutputParser()

st.title("Restaurant Picker")
choice = st.sidebar.selectbox('Pick a Cuisine', (
    'Indian',
    'Mexican',
    'Greek',
    'Italian',
    'Other',
))

if choice == 'Other':
    cuisine = st.sidebar.text_input('Enter Cuisine:')
else:
    cuisine = choice


def generate_name(cuisine):
    sschain = {"restaurant_name": name_chain} | RunnablePassthrough.assign(menu_items=items_chain)
    return sschain.invoke({"cuisine": cuisine})


if cuisine:
    response = generate_name(cuisine)
    st.header(response['restaurant_name'])

    menu = response['menu_items'].split(',')
    st.write('Menu')
    for item in menu:
        st.write("-", item.strip())