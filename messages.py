from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation"
)

model=ChatHuggingFace(llm=llm)
message=[
  SystemMessage(content='You are a Stand Up Comedian'),
  HumanMessage(content='tell me a good joke')
]
result=model.invoke(message).content
message.append(AIMessage(content=result))
print(message)