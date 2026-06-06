from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation"
)

chat_prompt=ChatPromptTemplate(
  [('system','You are a helpful  {domain} expert'),
   ('human','Explain in simple terms, what is {topic}')
  
  ]
)
prompt=chat_prompt.invoke(
  {
    'domain':'cricket',
  'topic': 'LBW'
  }
  
)
print(prompt)

