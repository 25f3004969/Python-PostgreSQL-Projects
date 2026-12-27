import os 
import sys
import psycopg2
database = sys.argv[1]
user = os.environ.get('PGUSER')
password = os.environ.get('PGPASSWORD')
host = os.environ.get('PGHOST')
port = os.environ.get('PGPORT')

with open('number.txt', 'r') as f:
    x = int(f.read().strip())
    
year = 2000 + 4*x 

conn = psycopg2.connect(dbname=database, user=user, password=password, host=host, port=port)

cur = conn.cursor()

query = "SELECT isbn_no FROM book_catalogue WHERE year = %s"

cur.execute(query, (year,))

rows = cur.fetchall()

for row in rows:
    print(row[0])
    
cur.close()
conn.close
