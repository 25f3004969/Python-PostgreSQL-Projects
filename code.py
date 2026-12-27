import os 
import sys
import psycopg2

with open('number.txt', 'r') as f:
    x = int(f.read())

year = 2000 + 5*x + 5

connection = psycopg2.connect(
    database = sys.argv[1],
    user = os.environ.get('PGUSER'),
    password = os.environ.get('PGPASSWORD'),
    host = os.environ.get('PGHOST'),
    port = os.environ.get('PGPORT'))

cursor = connection.cursor()

query = f"select isbn_no from book_catalogue where year = {year}"

cursor.execute(query)

rows = cursor.fetchall()
for row in rows:
    print(row[0])
    
cursor.close()
connection.close()    