from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
llm =  init_chat_model(model="llama-3.1-8b-instant", temperature=1,model_provider="groq")
response = llm.invoke("Tell me a completly new riddle.Dont use common riddle")
print(response.content)
