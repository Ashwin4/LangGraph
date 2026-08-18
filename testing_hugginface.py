from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline

hf = pipeline(
    "text-generation",
    #model="distilgpt2",
    model="gpt2",
    max_new_tokens=50,
    do_sample=True,
    #it--40
    #ml--20
    #like--15
    #...
    temperature=0.9,
    return_full_text=True   # IMPORTANT
)

llm = HuggingFacePipeline(pipeline=hf)

response = llm.invoke("artificial intelligence is ")
print("RAW OUTPUT:", repr(response))


"""

temperature:
-------------

min 0 to max 2

normally model predicts next token probabilites

temp reshapes those probabilities

-->low temp-->pick the most likely word--
-->high temp-->pick less likely word---

do_sample=True--->it enables the random sampling

Here the output we got is wrong-->the model we used is old model..

it s just guessing it dont have resoning ability

so not answering

this is called hallucination


"""