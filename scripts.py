import csv
import psycopg2
import json
from psycopg2 import sql

# Database connection details
db_params = {
    'dbname': 'signals_2',
    'user': 'signals',
    'password': 'insecure',
    'host': 'localhost',
    'port': 5409
}

# CSV file path
csv_file_path = 'signals_category.csv'

# PostgreSQL table name
table_name = 'public.signals_category'

# Connect to the PostgreSQL database
conn = psycopg2.connect(**db_params)
cur = conn.cursor()

# Read CSV and insert data into the table
with open(csv_file_path, 'r', newline='', encoding='utf-8') as csv_file:
    csv_reader = csv.reader(csv_file)
    header = next(csv_reader)

    for row in csv_reader:
        # Parse the JSON field and replace single quotes with double single quotes
        print(row[16])
        extra_properties = json.loads(row[16])  # Assuming 'extra_properties' is the correct column index
        print(row[16])
        extra_properties_str = json.dumps(extra_properties).replace("'", "''")
        print(extra_properties)
        # Replace the JSON field value in the row
        row[16] = extra_properties_str
        insert_query = sql.SQL("INSERT INTO {} ({}) VALUES ({})").format(
            sql.Identifier(table_name),
            sql.SQL(', ').join(map(sql.Identifier, header)),
            sql.SQL(', ').join(sql.Placeholder() * len(header))
        )

        cur.execute(insert_query, row)

# Commit changes and close connection
conn.commit()
cur.close()
conn.close()

print("Data insertion completed.")
