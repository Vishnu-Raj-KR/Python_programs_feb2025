# create table and insert values in python
import mysql.connector
mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vishnuraj@123",
    database="february_2025"
)
obj=mydb.cursor()
obj.execute("create table demotable(id int,name varchar(50))")
obj.execute("show tables")
for i in obj:
    print(i)
obj.execute("insert into demotable values(1,'amal')")
obj.execute("insert into demotable values(2,'deepak')")
obj.execute("insert into demotable values(3,'vimal')")
obj.execute("select * from demotable")
for i in obj:
    print(i)