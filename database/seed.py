import psycopg2


DATABASE_CONFIG = {
    "host": "127.0.0.1",
    "port": 5433,
    "database": "kudos_wall",
    "user": "postgres",
    "password": "postgres"
}


campuses = [
    "Bengaluru",
    "Pune",
    "Dantewada",
    "Delhi"
]


tags = [
    "helpful",
    "creative",
    "patient",
    "teamwork",
    "curious",
    "resilient"
]


def seed_data():

    connection = psycopg2.connect(**DATABASE_CONFIG)

    cursor = connection.cursor()

    try:

        for campus in campuses:

            cursor.execute(
                """
                INSERT INTO campuses (name)
                VALUES (%s)
                ON CONFLICT (name) DO NOTHING
                """,
                (campus,)
            )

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

        print("Seed data inserted successfully.")

    except Exception as error:

        connection.rollback()

        print("Error:", error)

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":
    seed_data()