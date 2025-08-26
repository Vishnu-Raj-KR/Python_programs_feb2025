import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vishnuraj@123"
)
print(mydb)
obj=mydb.cursor()
obj.execute("show databases")
for i in obj:
    print(i)
    print(type(i))