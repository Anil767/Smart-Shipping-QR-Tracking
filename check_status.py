import sqlite3

connection = sqlite3.connect("shipping.db")

cursor = connection.cursor()

cursor.execute("""
SELECT container_id, status
FROM containers
WHERE container_id = ?
""", ("CONT-1001",))

result = cursor.fetchone()

print("Container ID:", result[0])
print("Current Status:", result[1])

connection.close()