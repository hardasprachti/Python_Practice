import sqlite3 as sql
conn=sql.connect('117-database.db')
# code='create table Employeemaster(EmpName varchar(20), sales int)'
statement = "update Employeemaster set Sales=250 where EmpName='Mohan'"
conn.execute(statement)
conn.commit()
conn.close()

