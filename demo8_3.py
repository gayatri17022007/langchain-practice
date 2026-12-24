#============================ topic explainer =====================================================
import os 
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(
    model = "gpt-4o-mini",
    api_key = os.getenv("OPENAI_API_KEY")
)

prompt = PromptTemplate.from_template(
    """
    Explain  {topic} to a beginner.
    
    use:
    - very simple hindi.
    - 5 important points.
    - a real life example.
    """
)

topic = input("Enter the topic :")

formated_prompt = prompt.invoke({"topic":topic})
response = llm.invoke(formated_prompt)
print(response.content)