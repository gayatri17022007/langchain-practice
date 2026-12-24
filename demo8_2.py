#================================================== recipe assistant ===================
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# create model
llm = ChatOpenAI(
     model = "gpt-4o-mini",
     api_key = os.getenv("OPENAI_API_KEY")
)
prompt = PromptTemplate.from_template(
    "Give mme a simple recipe in  for dish {dish}.Explain it step by step."
)

dish = input("Enter the dish name :")

formatted_prompt = prompt.invoke({"dish": dish})
response = llm.invoke(formatted_prompt)
print(response.content)