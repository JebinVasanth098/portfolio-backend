from pgvector.psycopg import register_vector

from app.services import content, database, gemini


async def rebuild_site_index() -> int:
    chunks = content.get_site_chunks()
    rows = []

    for chunk in chunks:
        embedding = await gemini.embed_text(
            chunk["text"],
            task_type="RETRIEVAL_DOCUMENT",
        )
        rows.append((chunk["source"], chunk["text"], embedding))

    with database.get_connection() as conn:
        register_vector(conn)

        with conn.cursor() as cur:
            # Replace the old index in one transaction.
            cur.execute("DELETE FROM site_chunks")
            cur.executemany(
                """
                INSERT INTO site_chunks (source, content, embedding)
                VALUES (%s, %s, %s)
                """,
                rows,
            )

    return len(rows)