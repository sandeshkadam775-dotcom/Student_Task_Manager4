import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "EuvKjyH5CPGxoQU.root",
        password = "TwiCsb0v9hhNYR4S",
        database = "student_task_manager",
        port = 4000
    )    

    return connection 