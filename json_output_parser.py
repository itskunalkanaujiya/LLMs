from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from dotenv import load_dotenv
load_dotenv()
parser=JsonOutputParser()
from langchain_core.prompts import PromptTemplate,load_prompt

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation"
   
)
model=ChatHuggingFace(llm=llm)


prompt_template=PromptTemplate(
  template="Write about a fictional character{format_instruction}",
  input_variables=[],
  partial_variables={'format_instruction': parser.get_format_instructions}
)
chain=prompt_template | model | parser

print(chain.invoke({}))