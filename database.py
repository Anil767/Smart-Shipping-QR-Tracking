import sqlite3

# Connect to database
connection = sqlite3.connect("shipping.db")

# Create cursor
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS containers (
    container_id TEXT PRIMARY KEY,
    product TEXT,
    quantity INTEGER,
    quality TEXT,
    origin TEXT,
    destination TEXT,
    status TEXT
)
""")

# Insert container details
cursor.execute("""
INSERT OR REPLACE INTO containers
VALUES (?, ?, ?, ?, ?, ?, ?)
""", (
    "CONT-1001",
    "Electronic Components",
    5000,
    "Grade A",
    "China",
    "Hyderabad, India",
    "In Transit"
))

# Save changes
connection.commit()

print("Container details saved successfully!")

# Close database
connection.close()