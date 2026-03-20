from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

response = llm.invoke("Plan a 2 day trip to Goa")
print(response)