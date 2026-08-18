
import os
import time
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough


load_dotenv("groq.env")

print("Groq key loaded:", os.getenv("GROQ_API_KEY") is not None)


llm = ChatGroq(
    model_name="llama-3.1-8b-instant"
)


prompt = ChatPromptTemplate.from_template(
    """
    Answer the question using ONLY the provided context.
    If the answer is not present, say "I don't know".

    Context:
    {context}
    

    Question: 
    {question}
    """
)


def create_vector_store():
    print(" Loading PDF documents...")
    loader = PyPDFDirectoryLoader("research_papers")
    documents = loader.load()

    print(" Splitting documents...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    docs = splitter.split_documents(documents)

    print("Creating embeddings (OpenAI)...")
    embeddings = OpenAIEmbeddings()

    print("Creating FAISS vector store...")
    vectorstore = FAISS.from_documents(docs, embeddings)

    print("Vector store ready!")
    return vectorstore

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

if __name__ == "__main__":

    vectorstore = create_vector_store()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    print("\n RAG system ready (type 'exit' to quit)")

    while True:
        query = input(" Your question: ")

        if query.lower() == "exit":
            print("Exiting.")
            break

        #retrieved_docs=retriever.invoke(query)

        start = time.process_time()
        docs=retriever.invoke(query)
        context_text=format_docs(docs)

        message=prompt.format_messages(context=context_text,question=query)
        
        response=llm.invoke(message)
        #response = rag_chain.invoke({"input": query})
        end = time.process_time()

        print(" Answer:")
        print(response.content)

        print(f" Time taken: {end - start:.2f} seconds")

        print("Retrieved Context:")
        for i, doc in enumerate(docs, 1):
            print(f"\n--- Chunk {i} ---")
            print(doc.page_content[:200])


            
