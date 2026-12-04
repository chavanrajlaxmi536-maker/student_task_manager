import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "2WQmRg5RgVf8aDu.root",
        password = "SVXRwHBD57B93k8A",
        database = "student_task_manager",
        port = 4000
    )

    return connection
