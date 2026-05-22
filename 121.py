import sqlite3 as sql
conn=sql.connect('117-database.db')
# code='create table Employeemaster(EmpName varchar(20), sales int)'
sql='select * from employeemaster'
cursor=conn.execute(sql)
for i, c in cursor:
    print (i,c)
# statement = "delete from Employeemaster where EmpName='Shweta'"
# conn.execute(statement)
# conn.commit()
# conn.close()

