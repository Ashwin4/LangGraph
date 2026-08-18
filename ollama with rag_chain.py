from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

#loading the document
loader=TextLoader("ai.txt")
docs=loader.load()

#split the text
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
splits=splitter.split_documents(docs)

print("the chunks are ready total chunks are ",len(splits))

#Embeddings
embeddings=OllamaEmbeddings(model="nomic-embed-text:latest")

#vector store
vectorstore=FAISS.from_documents(splits,embeddings)

#retriever
retreiver=vectorstore.as_retriever(searc_kwargs={"k":3})

#prompt
prompt=ChatPromptTemplate.from_template("""
You are the strict question and answering assistant
Rules:
-Use only the provided context
-Do not add outside knowledge
-If the answer is not present, say :"Not found in the document"

Context:
{context}

Question:
{question}

Answer:


                                        
                                        
                                        """)

#Runnable RAG chain
rag_chain=(
    {
        "context":retreiver,
        "question":RunnablePassthrough()
    }
    |prompt
    |Ollama(model="llama3")
)

#query
query="what is machine learning regarding the context?"

response=rag_chain.invoke(query)

print("\n-------Answer is ----------\n")
print(response)

