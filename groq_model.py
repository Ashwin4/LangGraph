from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

#pip install langchain_groq

load_dotenv("groq.env")

llm = ChatGroq(model_name="llama-3.1-8b-instant")

print(llm.invoke("Explain RAG in one line interms artificial intelligence"))


"""

Groq-->Very FAst AI model execution for LLM

here we can use LLM with extremely high speed and low latency

Groq built a a custom AI chip called LPU-->Language processing unit

when compare to the GPu the tokens speed is very high on groq and latency is very low.

LAtency means resoponse time.






"""