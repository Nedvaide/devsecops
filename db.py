import psycopg2

connect = psycopg2.connect(
    dbname="mydatabase",
    user="myuser",  
    password="mypassword",
    host="localhost"
)

