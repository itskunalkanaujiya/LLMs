from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
llm=HuggingFaceEndpoint(
   repo_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation",
    max_new_tokens=100
)
model=ChatHuggingFace(llm=llm)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
query = st.text_input("Enter your Query")

chat_template=ChatPromptTemplate(
  [
    ('system','You are a Cricket Expert'),
MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')

  ]
)

if st.button("Ask"):
    prompt=chat_template.invoke({
        'chat_history':st.session_state.chat_history,
        'query':query
        })
    messages = prompt.to_messages()
    output=model.invoke(messages)
    st.session_state.chat_history.extend(messages)   
    st.session_state.chat_history.append(output) 
    st.write(output.content)

