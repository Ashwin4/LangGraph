from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama


loader=TextLoader("ai.txt")
docs=loader.load()

splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
splits=splitter.split_documents(docs)

print("the chunks are ready total chunks are ",len(splits))

#Embeddings
embeddings=OllamaEmbeddings(model="nomic-embed-text:latest")

#vector store
vectorstore=FAISS.from_documents(splits,embeddings)

#query
query="what is ai regarding the context?"

retreiver=vectorstore.as_retriever(searc_kwargs={"k":3})

retreived_docs=retreiver.invoke(query)

print("Retreived docs are ",len(retreived_docs))


#context
context=" ".join(doc.page_content for doc in retreived_docs)

print("\n******************the context  is ************* ")
print(context)
print("******************************")

#prompt
prompt=f"""
You are the strict question and answering assistant
Rules:
-Use only the provided context
-Do not add outside knowledge
-If the answer is not present, say :"Not found in the document"

Context:
{context}

Question:
{query}

Answer:

"""


#llm
llm=Ollama(model="llama3")

response=llm.invoke(prompt)

print("\n******************the ansswer is ************* ")
print(response)
print()