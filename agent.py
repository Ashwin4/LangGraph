from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate

# LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Tool definition
@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

tools = [add_numbers]

# Bind tools to LLM -->Creates AGent
llm_with_tools = llm.bind_tools(tools)
#After biding here LLM decide to call the tool

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Use tools when needed."),
    ("human", "{input}")
])

# Chain
chain = prompt | llm_with_tools

# Run
response = chain.invoke({"input": "Add 5 and 7"})

if response.tool_calls:
    for call in response.tool_calls:
        if call["name"]=="add_numbers":
            result=add_numbers.invoke(call["args"])
            print("The answer is ",result)
else:
    print("LLM ANSwer is ",response.content)



