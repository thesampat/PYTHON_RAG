import psycopg2
import psycopg2

conn = psycopg2.connect(
    dbname="payg",
    password="sam123",
    user="postgres",
    host="localhost",
    port="5432",
)

cur = conn.cursor()


def save_embedding(content, embedding):
    cur.execute(
        """
        INSERT INTO documents (content, embedding)
        VALUES (%s, %s)
        """,
        (content, embedding),
    )

    conn.commit()

    print("saved")


def search_similar(query_embedding):
    cur.execute(
        """
        SELECT content
        FROM documents
        ORDER BY embedding <-> %s::vector
        LIMIT 3
        """,
        (query_embedding,),
    )

    return cur.fetchall()
