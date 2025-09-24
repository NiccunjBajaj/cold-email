from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    temperature=0,
    model = "llama-3.3-70b-versatile"
)

response = llm.invoke("The first person to land on moon was?")
print(response.content)