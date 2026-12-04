import psycopg2


connection = psycopg2.connect(
    host="localhost",
    port=5432,
    database="kudos_wall",
    user="postgres",
    password="your_password"
)

cursor = connection.cursor()


campuses = [
    "Bengaluru",
    "Pune",
    "Dantewada",
    "Delhi"
]


for campus in campuses:
    cursor.execute(
        """
        INSERT INTO campuses (name)
        VALUES (%s)
        ON CONFLICT (name) DO NOTHING
        """,
        (campus,)
    )


tags = [
    "helpful",
    "creative",
    "patient",
    "teamwork",
    "curious",
    "resilient"
]


for tag in tags:
    cursor.execute(
        """
        INSERT INTO tags (name)
        VALUES (%s)
        ON CONFLICT (name) DO NOTHING
        """,
        (tag,)
    )


connection.commit()

cursor.close()
connection.close()

print("Seed data inserted successfully!")