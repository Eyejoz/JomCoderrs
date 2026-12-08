from dotenv import load_dotenv
import os
import psycopg

load_dotenv()
with psycopg.connect(os.environ["SUPABASE_DB_URL"]) as conn:
    print(conn.execute("select 1").fetchone()[0])
