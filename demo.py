"""
প্রথমে ডাটাবেস তৈরি করা
CREATE DATABASE demodb;

or 


import mysql.connector

root_db = mysql.connector.connect(
    host="localhost",
    user="root",              # root ব্যবহার করো
    passwd="root_password"    # root password
)
root_cursor = root_db.cursor()

db_name = "demodb"
app_user = "user"
app_pass = "1234"


root_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")

User কে ডাটাবেসে সব permission দেওয়া

root_cursor.execute(f"GRANT ALL PRIVILEGES ON {db_name}.* TO '{app_user}'@'localhost' IDENTIFIED BY '{app_pass}'")
root_cursor.execute("FLUSH PRIVILEGES")  # MySQL privileges refresh করা
root_db.close()

"""


import mysql.connector

mydb =mysql.connector.connect(
    host="localhost",
    user="user",
    passwd="1234",
    database="demodb"
)

mycursor =mydb.cursor()
mycursor.execute("show databases")

for db in mycursor :
    print("Databae = ", db)
    
mycursor.execute("create table if not exists student (id INT  PRIMARY KEY, name VARCHAR(255), age INT)")

mycursor.execute("show tables")

for tb in mycursor :
    print("Table = ", tb)
    
student_number = int(input("How many students you want to add = "))

for i in range(student_number) :
     
    sid=int(input("enter "+str(i+1)+" student id = "))
    sname =input("enter "+str(i+1)+" student name = ")
    sage =input("enter "+str(i+1)+" student age = ")
    
    mycursor.execute("insert into student (id,name,age) values (%s,%s,%s)",(sid,sname,sage))
    mydb.commit()
    
mycursor.execute("select * from student order by id DESC")
showtable = mycursor.fetchall()
for show in showtable :
    print(show)
    