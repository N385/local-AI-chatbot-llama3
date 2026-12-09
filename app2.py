import os
from langchain_ollama import OllamaLLM
os.environ["LANGCHAIN_TRACING"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGCHAIN_API_KEY"] = "**************"
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGCHAIN_PROJECT"] = "Ollama-Chatbot-Assignment"
llm = OllamaLLM(model="tinyllama")

prompt = "Explain what a local LLM is in two simple sentences."
response = llm.invoke(prompt)

print("Prompt:", prompt)
print("Response:", response)
