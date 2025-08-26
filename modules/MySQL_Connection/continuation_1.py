import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vishnuraj@123",
    database="february_2025"
)
obj=mydb.cursor()
obj.execute("Show tables")
for i in obj:
    print(i)