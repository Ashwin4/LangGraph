from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words"
)

print(prompt.format(topic="LangChain"))
print(prompt.format(topic="AI"))
print(prompt.format(topic="Deep Learning"))
print(prompt.format(topic="Machine Learning"))

print()


