import mysql.connector

mydb = mysql.connector.connect(
    
  host="localhost",
  user="user",
  passwd="1234",
  database="simple_site"
)

mycursor = mydb.cursor()
mycursor.execute("select * from people")


result = mycursor.fetchone()
print(result)

one =mycursor.fetchall()
print(one)
    
    