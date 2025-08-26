import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vishnuraj@123",
    database="february_2025"
)
obj=mydb.cursor()
obj.execute("select * from teachers")
result=obj.fetchall()
for i in result:
    print("name  :",i[1])
