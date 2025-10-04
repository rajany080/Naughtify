from .base import DBBackend
import psycopg2


class PostgresBackend(DBBackend):
    """Postgres backend using psycopg (psycopg3) when available.

    This implementation keeps `connect()` synchronous so callers can run it
    in a thread when used from async code.
    """

    def connect(self):

        # psycopg2.connect accepts a connection string
        return psycopg2.connect(self.db_url)
