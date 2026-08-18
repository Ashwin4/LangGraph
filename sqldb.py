"""
Project 1:
----------

Connection llm with relational database
----------------------------------------


#2 options

1.MYsql/Postgresql-->local machine--server//Try install on local machine

For installing postgresql check reference video
https://www.youtube.com/watch?v=SBEtF7EfY6w&t=2s


2.SQLite-->comes along with python--no server

sqllite3 is light weight RDBMS
it does not requires any server
it stores entire database into single file

Mobile application
small web application


=================================================================================
i want to see the results in web applications

Streamlit--make our python code to web application
no html
no css
no javascript

pip install streamlit







"""

import sqlite3

##connect to sqlite3

connection=sqlite3.connect("emp.db")

#create an object to communicate with db--insert,create

cursor=connection.cursor()

#create the table

table_info="""
create table EMP(NAME VARCHAR(25),AGE INT,TECH VARCHAR(25),LOCATION VARCHAR(25),SALARY INT)
"""

cursor.execute(table_info)

#insert some data into table

cursor.execute(""" insert into EMP values("AK",26,"AI","India",100000)""")
cursor.execute(""" insert into EMP values("Vishnu",26,"Cloud engineer","china",60000)""")
cursor.execute(""" insert into EMP values("Vikram",26,"Bigdata","USA",200000)""")
cursor.execute(""" insert into EMP values("Kiranmayi",26,"AI","India",90000)""")
cursor.execute(""" insert into EMP values("Swathi",28,"Devops","Japan",80000)""")



#Display the records

print("the inserted records are")
data=cursor.execute(""" select * from EMP""")
for row in data:
    print(row)


#commit the changes in the database
connection.commit()
connection.close()

"""
(langchain_env) PS C:\Users\jaiam\OneDrive\Desktop\LangChain_Project> & c:\Users\jaiam\OneDrive\Desktop\LangChain_Project\langchain_env\Scripts\python.exe c:/Users/jaiam/OneDrive/Desktop/LangChain_Project/sqldb.py
the inserted records are
('AK', 26, 'AI', 'India', 100000)
('Vishnu', 26, 'Cloud engineer', 'china', 60000)
('Vikram', 26, 'Bigdata', 'USA', 200000)
('Kiranmayi', 26, 'AI', 'India', 90000)
('Swathi', 28, 'Devops', 'Japan', 80000)
(langchain_env) PS C:\Users\jaiam\OneDrive\Desktop\LangChain_Project> 
"""