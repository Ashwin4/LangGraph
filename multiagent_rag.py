"""

Multi agent RAG system
----------------------

Instead of one pipeline we use multiple intelligent agents colloborating to retrieve,and generate the answers

HEre we have diff knowlege solurces,we want better reasoing...

Diff types of agents in Multi RAG:
------------------------------------

1.planner agent-->understand the query,Deciding wht to do,ddivide the task

2.Retreive agents--pdf retreiver,database retreiel,web search ....

3.Combined agent-combine all the reterived info,generate final answer


Her e we need to develop multi agent rag
1.Class multiagentState(Typeddict):
    query:
    plan
    docs:
    answer:
    feedback:

Next model ---model also ready
2.llm=chatopenai(model =modelname)

3.Agents

def planner(state):
    pass
def retriever1(state):
    pass
def retriever2(state):
    pass
........

#Building the graph

graph=Stategraph()
graph.add_node("Planner,plannere)
graph.add_node("reteriver,retreiver1)
......

graph.set_entrypoint(planner)

graph.add_edge(planner,reterever1)

graph.add_edge(reterever1,retreiver2)

............

app=graph.compile()


app.invoke()



"""