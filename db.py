import os

import psycopg2


def connect():
    """Connect to PostgreSQL using the standard PG* environment variables.

    The defaults match docker-compose.yml.
    """
    return psycopg2.connect(
        dbname=os.environ.get("PGDATABASE", "abtestdb"),
        user=os.environ.get("PGUSER", "postgres"),
        password=os.environ.get("PGPASSWORD", "postgres"),
        host=os.environ.get("PGHOST", "localhost"),
        port=os.environ.get("PGPORT", "5432"),
    )
