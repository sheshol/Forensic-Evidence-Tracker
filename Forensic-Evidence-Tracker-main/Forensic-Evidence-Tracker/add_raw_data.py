import sqlite3

# Connect to your database
conn = sqlite3.connect('forensic.db')
cursor = conn.cursor()

try:
    # 1. Add dummy CASES (Matching your cases table)
    # Columns: case_id, case_name, client, priority, status
    cursor.execute("INSERT INTO cases VALUES ('C001', 'Project Alpha', 'GCSec', 'High', 'Open')")
    cursor.execute("INSERT INTO cases VALUES ('C002', 'Project Beta', 'Police', 'Medium', 'Closed')")
    
    # 2. Add dummy EVIDENCE (Matching your evidence table)
    # Columns: evidence_id, case_id, evidence_type, description, location, status
    cursor.execute("INSERT INTO evidence VALUES ('EV001', 'C001', 'Laptop', 'Suspicious laptop', 'Office', 'In Lab')")
    cursor.execute("INSERT INTO evidence VALUES ('EV002', 'C001', 'USB Stick', 'Found in desk', 'Office', 'In Lab')")
    
    # 3. Add dummy INVESTIGATORS (Matching your investigators table)
    # Columns: investigator_id, name, specialisation, email
    cursor.execute("INSERT INTO investigators VALUES ('I001', 'John Doe', 'Cyber Security', 'john@gcsec.com')")

    conn.commit()
    print("Dummy data added successfully! You can open main.py now.")

except Exception as e:
    print("Error adding data:", e)

conn.close()
