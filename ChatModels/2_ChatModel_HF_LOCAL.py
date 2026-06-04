from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-72B-Instruct",  # ✅ Try this
    task="text-generation",
    pipeline_kwargs=dict(
      temperature=0.5,
      max_new_tokens=100
)
   
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("Who is the prime minister of india")
print(result.content)