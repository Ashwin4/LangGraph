from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# prompt
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words"
)

# llm
llm = ChatOpenAI(model="gpt-4.1-mini")

# chain
chain = prompt | llm
#prompt template-->OpenAI--->RunnableSequence
#here the | means -->sending output of the left into the input of the right

# run chain
result = chain.invoke({"topic": "Artificial Intelligence"})

print(result)
print("@@@@@@@@")
print(result.content)
