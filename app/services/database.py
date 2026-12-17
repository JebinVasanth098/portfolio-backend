import os
import dotenv
import psycopg

dotenv.load_dotenv()
    
def get_connection() -> psycopg.Connection:
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set")

    return psycopg.connect(database_url, connect_timeout=10)