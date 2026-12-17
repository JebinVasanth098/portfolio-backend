from pgvector.psycopg import register_vector

from app.services import database, gemini


async def retrieve_site_chunks(
    question: str,
    top_k: int = 4,
) -> list[dict]:
    query_embedding = await gemini.embed_text(
        question,
        task_type="RETRIEVAL_QUERY",
    )

    with database.get_connection() as conn:
        register_vector(conn)

        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT source, content, 1 - (embedding <=> %s) AS similarity
                FROM site_chunks
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (query_embedding, query_embedding, top_k),
            )
            rows = cur.fetchall()

    return [
        {"source": source, "text": content, "similarity": float(similarity)}
        for source, content, similarity in rows
    ]