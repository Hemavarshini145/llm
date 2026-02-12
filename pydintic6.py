from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableBranch

# LLM
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# Output parser (FIXED)
parser = StrOutputParser()

# Prompt
classifier_prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer only POSITIVE or NEGATIVE"),
    ("human", "{text}")
])

# Classifier chain
classifier_chain = classifier_prompt | llm | parser

# Classification function
def classify(text):
    sentiment = classifier_chain.invoke({"text": text}).strip().upper()
    return {
        "text": text,
        "sentiment": sentiment
    }

classifier_runnable = RunnableLambda(classify)

# Positive & Negative chains (FIXED)
positive_chain = RunnableLambda(
    lambda x: f"Positive Review: {x['text']}"
)

negative_chain = RunnableLambda(
    lambda x: f"Negative Review: {x['text']}"
)

# Conditional branching (FIXED)
conditional_chain = RunnableBranch(
    (lambda x: x["sentiment"] == "POSITIVE", positive_chain),
    (lambda x: x["sentiment"] == "NEGATIVE", negative_chain),
    RunnableLambda(lambda x: "Unknown sentiment")
)

# Final chain
final_chain = classifier_runnable | conditional_chain

# Test
print(final_chain.invoke("The movie was super"))
print(final_chain.invoke("The movie was boring"))
