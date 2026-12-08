# Chapter 15 onward: a new server-side database connection for each transaction.
import psycopg

from config import required


def connection():
    return psycopg.connect(required("SUPABASE_DB_URL"))
