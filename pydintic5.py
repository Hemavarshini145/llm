from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel


prompt_Template = ChatPromptTemplate.from_messages([
    ("system", "You are a movie summarizer"),
    ("human", "Summarize the movie in brief: {input}")
])

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
str_parser = StrOutputParser()


linkedin_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a LinkedIn post generator"),
    ("human", "Create a LinkedIn post for the following text: {text}")
])

chain_linkedin = linkedin_prompt | llm | str_parser

insta_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an Instagram post generator"),
    ("human", "Create an Instagram post for the following text: {text}")
])

chain_insta = insta_prompt | llm | str_parser


final_chain = (
    prompt_Template
    | llm
    | str_parser
    | RunnableParallel({
        "linkedin": chain_linkedin,
        "instagram": chain_insta
    })
)

response = final_chain.invoke({"input": "remo"})
print(response)