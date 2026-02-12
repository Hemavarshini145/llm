from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

search_tool = DuckDuckGoSearchRun()
wiki_tool = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper()
)

query = "current news in America"

duck_result = search_tool.run(query)
wiki_result = wiki_tool.run("United States current events")

final_prompt = f"""
Using the information below, summarize the current major news in America.

DuckDuckGo result:
{duck_result}

Wikipedia result:
{wiki_result}
"""

response = llm.invoke(final_prompt)
print(response.content)
