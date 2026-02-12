from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda 

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a assistant"),
    ("human", "{input}")
])

llm = ChatGroq(model="llama-3.1-8b-instant",temperature=0)


str_parser = StrOutputParser()
def dictonary_maker(text:str)->dict: 
 

 return{"text":text}
dictonary_maker_runnable=RunnableLambda(dictonary_maker)
prompt_post=ChatPromptTemplate.from_messages({
 ("system","You are a social media generator"),
 ("human","Create a post for the following text for LinkedIn:{text}")
 
})
llm = ChatGroq(model="llama-3.1-8b-instant",temperature=0)
str_parser=StrOutputParser()
chain = prompt_template|llm|str_parser|dictonary_maker_runnable|prompt_post|llm|str_parser
response=chain.invoke("give as short story")
print(response)

