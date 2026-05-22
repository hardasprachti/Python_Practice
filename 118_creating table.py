import sqlite3 as sql
conn=sql.connect('117-database.db')
code='create table Employeemaster(EmpName varchar(20), sales int)'
conn.execute(code)

