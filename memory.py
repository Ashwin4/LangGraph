from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

# LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Prompt with memory placeholder
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])

# Base chain
chain = prompt | llm

# Store chat histories (per session)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# Add memory to chain
conversation = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input"
)

# Run conversation
print(conversation.invoke(
    {"input": "Hi, my name is AK"},
    config={"configurable": {"session_id": "user1"}}
).content)

print(conversation.invoke(
    {"input": "What is my name?"},
    config={"configurable": {"session_id": "user1"}}
).content)

print("***********************************************************")
print("the user 1 is---> ",store["user1"])
