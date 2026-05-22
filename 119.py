import sqlite3 as sql
conn=sql.connect('117-database.db')
# code='create table Employeemaster(EmpName varchar(20), sales int)'
statement = "insert into Employeemaster(EmpName,sales) values('Mohan',100), ('Shweta', 200),('Jinu',300)"
conn.execute(statement)
conn.commit()
conn.close()

