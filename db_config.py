import mysql.connector

def get_database_connection():

   connection=mysql.connector.connect(

        host="" \
        "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="LZvGFsQ6ima5NPn.root",
        password="7lOhBQGsOWKM5r3J",
        database="student_task_manager",
        port=4000
   )
   return connection