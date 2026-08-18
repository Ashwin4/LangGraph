from typing import TypedDict

from langgraph.graph import StateGraph

#define the state
#thinking node
#acting node
#create a graph
#Add the nodes to the graph
#Define edges
#Compile
#Run it

#To define the state ---Memory of the agent

#Type dict is define dictt with fixed keys and data types
#now the dict must follow the schema(structure)
#langgraph is stateful framework it constantly passes a state between nodes
#state-->node1-->update the state--->node2--update the state........
class AgentState(TypedDict):#structured
    number:int
    step:str
    result:str

#state={key value pairs}#unstructured

#1.Node creation--Thinking node
def think_node(state:AgentState):
    n=state["number"]
    if n<10:
        state["step"]="Multiply"
    else:
        state["step"]="Divide"
    return state


#2.Act node

def action_node(state:AgentState):
    n=state["number"]

    if state["step"]=="Multiply":
        state["result"]=f"Multiplied result is {n*2}"
    else:
        state["result"]=f"Division result is {n/2}"
    return state


#Create the graph

graph=StateGraph(AgentState)

#add nodes to the graph
graph.add_node("Thinking",think_node)
graph.add_node("Act",action_node)

#Define the edges
graph.set_entry_point("Thinking")
graph.add_edge("Thinking","Act")


#compile the graph
#graph-->executable agent
app=graph.compile()

print(app.get_graph().draw_ascii())
#input to the agent

intial_step={
    "number":12,
    "step":"",
    "result":""
}

#run the agent here
output=app.invoke(intial_step)

print(output)
