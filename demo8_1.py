# ======================== prompt templte with singlr variable
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(
    model = "gpt-4o-mini",
    api_key = os.getenv("OPENAI_API_KEY")
    
)

prompt = PromptTemplate.from_template("Explai the {topic} in simple english in 3 sentenses.")
topic = input("Enter the topic:")
formatted_prompt = prompt.invoke({"topic": topic})
response=llm.invoke(formatted_prompt)
print("\n===============================================")
print(type(llm)) # ChatOpenAI
print("\n===============================================")
print(llm) # complete metadata about llm 
print("\n===============================================")
print(type(prompt)) #PromptTemplate 
print("\n===============================================")
print(prompt) # input_variables=['topic'] input_types={} partial_variables={} template='Explai the {topic} in simple english in 3 sentenses.'
print("\n===============================================")
print(prompt.inuput_variables) #['topic]
print(type(formatted_prompt)) #StringPromptValue
print("\n===============================================")
print((formatted_prompt)) # text='Explai the langchain in simple english in 3 sentenses.'
print("\n===============================================")
print(formatted_prompt.text) #Explai the langchain in simple english in 3 sentenses.
print("\n===============================================")
print(formatted_prompt.to_string()) #Explai the langchain in simple english in 3 sentenses.
print(type(response))#AIMessage
print("\n===============================================")
print(response) # content with metadata
print("\n===============================================")
print(response.content) # only content of the response
print("\n===============================================")
print(type(response.content)) # str
print("\n===============================================")

