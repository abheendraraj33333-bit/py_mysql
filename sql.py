import mysql.connector 

connector = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="bigdata"
)
if connector.is_connected():
    print("Connected successfully")

#cursor = connector.cursor() # used to execute query in mysql  and return the output in this console
#cursor.execute("select * from employee") # get all the records from the table
#rows = cursor.fetchall()
#for i in rows:
#    print(i)

#cursor = connector.cursor() 
#cursor.execute("select location ,count(*) from employee group by location") 
#result = cursor.fetchall()
#new = {}
#for i in result:
#    new[i[0]] = i[1]
#print(new)

cursor = connector.cursor() 
cursor.execute("select distinct location from employee") 
rows = cursor.fetchall()
print([i[0] for i in rows])
