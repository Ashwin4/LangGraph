from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4.1-mini")
response = llm.invoke("What is LangChain in one sentence?")
print(response.content)
