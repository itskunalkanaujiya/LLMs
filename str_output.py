from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()
parser=StrOutputParser()
from langchain_core.prompts import PromptTemplate,load_prompt

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation"
   
)
model=ChatHuggingFace(llm=llm)

prompt_template1=PromptTemplate(
  template="Write a detailed report on {topic}",
  input_variables=['topic']
)


prompt_template2=PromptTemplate(
  template="Write a 5 line summary on {text}",
  input_variables=['text']
)



chain=prompt_template1 | model | parser | prompt_template2| model | parser

result=chain.invoke({
  'topic': 'black hole'
})
print(result)