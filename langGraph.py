"""
This is from AI Video # 97
Docstring for langGraph
------------------------
It is a framework usedd to build stateful,multi agents that can think,plan,and act in loops
like autonomous sysytems.

stateful-->The sysytem remebers what happened before and it will uses in the next step.

act in loops like autonomous sysytems means-->
Think-->aACt-->Observe-->think again-->Act again-->Final answer

##########################################################################################



LangGraph built on top of langchain.

Langchain-->Tools and agents
LangGraph-->Stateful,Workflows for agentic environment and some advanced options to control the flow


Problems with langchain agents:
--------------------------------
1.Its very hard to control the mutli step reasoning
----------------------------------------------------
wht is multi step reasoning:
-----------------------------
Agent must,
1.Understnad the problem
2.Break into sub tasks
3.Execute the steps
4.Combine the results

Example:
--------
Analyze CSV file-->Find trends-->create summary



How langchain agents reasoning?

Reasongin:
---------

The step by step thinking process an agent uses to decide what action to take.
not just answering directly but,
Think
plan
choose the tools
observe the results
Decide next step

When we can call it as Normal LLM(witout reasoning):
It gives answer directly

Agent with reasoning:
--------------------
user->think->decide the tool-->USe the tool-->Observe the -->think--Final answer

How langchain agents actaully reasoning:
------------------------------------------

Langchain agents use a pattern called ReAct ,

-->ReAct--(Reason +Act)



-->Prompt driven reasoningn:
-------------------------------
sometimes the prpmpt force to reasoning

the prompt instructed the model to reason

this is what prompt driven reasoning

Solve step by step and exaplin your reasonng
what is 29*1986

Output:
-------
step1
step2
.....



Flow here is
-------------

LLM thinks--->Choose the tool-->Reapeat it 



Problem here is:
-----------------

Reasoning is hidden inside the prompt text
WE cannot explicitly control the steps
hard to enforce the logic like-->step 1 must run before step2,Retry if fails....


why this problem?
------------------

Because trandional langchian agents are prompt based not workflow based.

Here that does not mean Langchain not follows the workflow, they follow the workflow it is limited..

A simple langchain agent workflow is like this:

2.Very poor state management
------------------------------

State here means everything agent knows during execution

like

{"user_goal:"",
"plan":
"tools":,
"errors":,
"progress":,
results:[]
step:

......
}

How well the system stores,updates and passes the information is State management.


here lanchain manage state like chat messagelist,memory details,

messages=[{"role":user,conetent},
..........
]


Simply in langchain the state stored as text but not as strucutered object.

Problmes caused by Poor state management are:
-----------------------------------------------

1.No structured workflow tracing
2.If agent fails its hard to debug 
3.here memory is not equals to state management.



3.It has diffculties to build the autonomus loops
--------------------------------------------------

This is main limitation

Loop means here Agent keep working until the goal is completed

like 

Think--Act--Observe---Retry--Improve--->finish


here lanchain probls here?

It is linear that is single pass

in langchain we cannot control the retry loops,error recovery loops,planinng loops...

Ex:
---

I want stock data and analyze the trend

Here if tool fails wht is behaviour of normal agent?

Tool failed-->agent stops or gives wrong error or answer...

Autonomous system how it should?
---------------------------------
Tool failed--->Update the state-->Try the alternative tool-->Continue loop

This is very hard to implment in Langchain agents.



4.There is no proper memory flow 
---------------------------------

Memory flow:
------------

How the information(thoughts,tools,pas steps) moves across the agents workflow

here it includes not only chat history there are so many other things are there like

-->Intermediante reaasoning
-->tools output
-->Plans
-->Errors
-->Decisions

Ex:
----

Task:Search weather,then compare with yesterday then suggest outfit.

LLM calls weather tool --
we get the result
inject that result to prompt as text


Here in the result there is no strcutred memory like

state={
"today weather":Rainy,
"yesterday weather":sunny"}

Instead of this it becomes a simple text.

"The weatheer tool returned rainy"

Here Real agents need A strucutred memory.









user-->llm-->answer--show the answer

Autonomus agents


#####################################################################################

A simple LLM CALL-->
Prompt--> LLM --> Output -->
A simple RSG -->
Simple tool calling-->

Langraph good for these types of problems:
Autonomus loops
complex branching
long running agent
multi agent workflow

Alternative for langraph:
-------------------------
CrewAI-->Role based multi agent system
AutoGen-->working with multiple agent
What is the difference between langraph and these alternatives?
langraph is more like a workflow engine for agents, it is more flexible and customizable 
than these alternatives.

langgraph--> state, graph branching looping
#####################################################################################
AI session # 99
What is graph?
---------------
A graph is a Strucutre made of nodes connected by edges

Graph=Nodes+Edges

A---->b--->C


What is Node?
-------------

A node is processing step or a function in thw workflow

A node is a set of tasks here.

Each node is a function that performs one task

Edges:
------
Edge decides wht happens next based on some condtions

if tool is needed-->go to the tool node
else-->go to some other node

An edge is the connection that tells which node runs next






"""


