import streamlit as st
import sqlite3
from pathlib import Path
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy import text
#python-->sql translator-->Database
#connects the DB
#It manages connections

from langchain_community.agent_toolkits import create_sql_agent
#It build the AGent--Here Agent is -->LLM that can use the tools
#Here the agent is doing-->Thinkning,Choose the tools,Execute actions,Observe the results,Answer

#how many rows are there in books table?

#step1:streamlit captures input
#agent.invoke(user query)
#Agent build prompt--tools list,table schema,user query

#LLM output:
#Thought:I should count rows
#Action:sql_db_query
#Action input:select count (*) from books;
#agent parse the action--tool name, wht is input--sql query
#toolkit executes SQL query(db.run(select count(*) from books))
#It calls the SQLalchemy engine...
#SqlAlchemy sends query to database
#database return the results

#LLm receive the output as 5
#llm genrate final answer--There are 5 rows in the boooks table
#streamlit print the answers



from langchain_community.utilities import SQLDatabase

#SQL database is a langchain wrapper around the SQLAlchmey
#The raw SQLAlchemy engine is not enough for LLM to understand the database
#The SQLDatabase class is a wrapper around the SQLAlchemy engine that provides additional 
# functionality for working with SQL databases in a more user-friendly way. It allows you to 
# easily query the database, retrieve metadata, and perform other common database operations 
# without having to write raw SQL queries.
#The raw SQLAlchemy engine knows how to communicate with the database
#but langchain SQL agent need database information like understanding the available table,schema....
#..and executing SQL throgh langchain SQL agent.
#It works around SQLAlchemy
#LLm needs schema information 
#Here SQLDatabase queries the database get metadata,fetch table names, schemas, columnnames
#After fethcing them sending LLm

# IQ IMP - Why does the LLM need schema informatio?
#The LLM needs schema information to understand the structure of the database, including 
# the names and types of tables and columns. This allows it to generate appropriate SQL 
# queries and provide accurate responses to user questions.
# Answer: If the LLM does not have schema information, it may generate incorrect or 
# invalid SQL queries,
# Imagine ur  database contains
# emp---ID, name,salary. department

# User asking; -- > Who has the highest salary?
# without schema information, the LLM may not know which table to query or which column to use for salary.
# withot schema information, the LLM might generate a query like "SELECT name FROM employees ORDER BY salary DESC LIMIT 1", which would fail if the table is actually named "emp" instead of "employees".
# select employee_name from employees order by income desending order.
# Once the agent inspects the schemas, it can construct something appropriate such assert
# select name, salary from emp order by salary desc limit 1;
# Schema information grounds the SQL generation in the actual database structure



from langchain_community.agent_toolkits import SQLDatabaseToolkit
#Toolkit--It is a toolkit converts database methods into AI tools.
#Toolkit-->sql_db_query,sql_db_schema,sqldb_list_table,sql_db_query_checker........
#Toolkit convert database capabilities into the tools so the agent can use

#from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

"""

If u dont use openai api then alternatives are groq and ollama

if it is groq means include these lines

from langchain_groq import ChatGroq

#pip install langchain_groq

load_dotenv("groqq.env")

llm = ChatGroq(model_name="llama-3.1-8b-instant")


if it is ollama


from langchain_community.llms import Ollama

llm=Ollama(model="llama3")


"""
# Streamlit 
st.set_page_config(page_title="Chat with SQL agent")
st.title("LangChain: Chat with SQL DB")

localdb = "USE_LOCALDB"
postgre = "USE_POSTGRESQL"

radio_opt = [
    "Use SQLite 3 database -- EMP.db",
    "Connect with my PostgreSQL database"
]

selected_opt = st.sidebar.radio(
    label="Choose the DB you want",
    options=radio_opt
)


#Choose the Database 

if radio_opt.index(selected_opt) == 1:
    db_url = postgre
    postgre_host = st.sidebar.text_input("Host")
    postgre_user = st.sidebar.text_input("User name")
    postgre_password = st.sidebar.text_input("Password", type="password")
    postgre_db = st.sidebar.text_input("Database name")
else:
    db_url = localdb




# AI Video # 96

#LLM 
from sqlalchemy import text
llm = ChatOpenAI(
    model="gpt-4o-mini",   
    temperature=0# It controls the randomness of the model's output. A temperature of 0 means 
    #the model will always choose the most likely next word, leading to more deterministic 
    # #and focused responses.
    #it controls the rendomness in model generation 
)
#If we exlocity set that to tempurature = 0, we asking the model to produce more consistent and deteministics responses, which is suitable for task such as SQL generation.
# If we don't specify tempurature, the model use the defult behaviour. 

#Config the Database function
#we need to install psycopg2 on this environment
#pip install psycopg2 It is installed psycopg2 ver 2.9.12

def configure_db(db_url,
                 postgre_host=None,
                 postgre_user=None,
                 postgre_password=None,
                 postgre_db=None):

    if db_url == localdb:
        base_dir = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
        dbfilepath = (base_dir / "emp.db").resolve()
        engine = create_engine(f"sqlite:///{dbfilepath}")
        return SQLDatabase(engine)

    elif db_url == postgre:

        if not all([postgre_host,
                    postgre_user,
                    postgre_password,
                    postgre_db]):
            st.error("Please provide all PostgreSQL details")
            st.stop()

        try:
            encoded_user = quote_plus(postgre_user)
            encoded_password = quote_plus(postgre_password)
            encoded_host = quote_plus(postgre_host)
            encoded_db = quote_plus(postgre_db)

            engine = create_engine(
                f"postgresql+psycopg2://{encoded_user}:{encoded_password}@{encoded_host}:5432/{encoded_db}",
                pool_pre_ping=True,
            )
            with engine.connect() as conn:
                conn.execute(text("SELECT 1")) # old entry conn.execute("SELECT 1")
            return SQLDatabase(engine)
        except Exception as e:
            st.error(f"Could not connect to PostgreSQL: {e}")
            st.stop()


if db_url == postgre:
    db = configure_db(
        db_url,
        postgre_host,
        postgre_user,
        postgre_password,
        postgre_db
    )
else:
    db = configure_db(db_url)


# ToolKit and Agent

toolkit = SQLDatabaseToolkit(db=db, llm=llm)
#here we have db connection and llm model
#but my llm cannot execute sql,access database..
#now we need some one to connect 
#that is my agent

#Sqldatabase tool kit---->Createsql_Agent---->Agent executor

#backend the SQLDatabasetookit automatically creates the tools like

#Tool name  --->sqldb_query,sqldb_schema,sqldb_list_tables........


#Agent creation

agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True, #u can check with True 
    return_intermediate_steps=True
)
#Agent + LLM + instructions + avilable toolki + decision
#LLM provides the resoning and language ability
#tools provide capabilities

# Here LLM receives input and generates output-->Question-->Answwer
# Agent:An agent use the tools to interact with an external system(database here) 



#Here the Agent Build the prompt
############################################
#you are an SQL agent
#you have access to these tools

#1.sql_query
#2.sql_schema
#3.sql_list_tables
#......

#Use tools to answer the question
##############################################

# Session State

if "messages" not in st.session_state:
    st.session_state.messages = []
    #structure is [{"role":"user","content":"hello"},{"role":"assistant","content":"hi"}]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

#session_State is temporary memory storage for current user session
#{"message":[]}

#after some time messages  exists
#After storing messages-->[{"role":"user",content:"how many tables are there"},
#{},{}]



#Input

user_query = st.chat_input("Ask questions regarding the database")

if user_query:
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )
    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):

        response = agent.invoke({"input": user_query})

        #user query is "highest salary employee from emp table"
        #Agent recevive {input:"highest salary employee from emp table"}
        #LLM Think-->Need schema first
        #uses sql_db_Schema from the toolkit--gets the schema like employee(id,name,salary)
        #Then thinks-->Need SQL query
        #Build the query-->select name from employee order by salary desc limit 1;
        #tool kit will execute this query
        #Now the database returns AK
        #LLM final response-->AK has highest salary.




      
        # Output extraction
 
        answer = response["output"]
        st.write(answer)

        # Intermediate steps
        # Showing SQL Execution Details
        steps=response.get("intermediate_steps",[])
        if steps:
            with st.expander("see SQL execution details"):
                for action,observation in steps:
                    st.write("Tool:",action.tool)
                    st.write("Input:",action.tool_input)
                    st.code(observation)
       
     
        #Saving the assistant answer
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
                # Save assistant answer to CSV via pandas
                import pandas as pd, datetime
                base_dir = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
                csv_path = base_dir / "C:/Users/jaiam/OneDrive/Desktop/LangChain_Project/assistant_answers.csv"
                df = pd.DataFrame([{"timestamp": datetime.datetime.utcnow().isoformat(), "role": "assistant", "content": answer}])
                df.to_csv(csv_path, mode="a", header=not csv_path.exists(), index=False)
                # Provide a download button for the CSV
                try:
                    with open(csv_path, "rb") as f:
                        csv_bytes = f.read()
                    st.download_button("Download conversation CSV", data=csv_bytes, file_name="assistant_answers.csv", mime="text/csv")
                except Exception as e:
                    st.warning(f"Could not prepare download: {e}")

        








#1.To show that as Table-->Convert that results to pandas dataframe
#2.On top of dataframe even we can perform some charts-->Automatically plots (bar/line/pie)
#3.Make that parameter "return_intermediate_steps=True" See all backend process
#4.Show genereted SQL query to the console-->
#-->thre are 9 tables-->select table name from information_Schema.tables.
#5.Enable the chat history to LLM

"""
User type the question

script run

Message saved in session state

User message displayed

Agent invoked

LLm reasons

SQL took executes

Finally answer generated

Answer displayed

Answer saved to session state

Next user input ---->Repeat the cycle...

"""
# open a terminal 
# enter streamlit run application.py
# Host localhost
# User name postgres
# Passwowd **** what we use to create DB ****
# Database name gcp
# schema of the emp database
# 