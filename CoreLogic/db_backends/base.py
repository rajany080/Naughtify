class DBBackend:
    """Abstract base class for database backends.

    Subclasses should implement a synchronous `connect()` method that returns a
    DB connection object (or raises on error). `connect()` may block, so the
    caller (core) will run it in a thread if used from async code.
    """

    def __init__(self, db_url: str, service_config: dict | None = None):
        self.db_url = db_url
        self.service_config = service_config or {}

    def connect(self):
        """Establish and return a database connection.

        Implementations should raise ImportError if a required driver is not
        installed, or a DB-specific exception on connection failure.
        """
        raise NotImplementedError()
