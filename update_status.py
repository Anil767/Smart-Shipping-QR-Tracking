import sqlite3

# Connect to database
connection = sqlite3.connect("shipping.db")

cursor = connection.cursor()

# Update container status
cursor.execute("""
UPDATE containers
SET status = ?
WHERE container_id = ?
""", ("Delivered", "CONT-1001"))

# Save changes
connection.commit()

print("Container status updated successfully!")

connection.close()