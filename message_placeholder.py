from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder


chat_prompt=ChatPromptTemplate(
  [
    ('system', 'You are an {website} assistant'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
  ]
)
chat_history=[]
with open('chat_history.txt') as f:
  chat_history.extend(f.readlines());

prompt=chat_prompt.invoke(
  {
    'website':'Amazon',
    'chat_history':chat_history,
    'query':'Where is my refund'
  }
)
print(prompt)