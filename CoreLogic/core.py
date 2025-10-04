import asyncio


class Naughtify:
    """Main entry for Naughtify service.

    Args:
        db_type: a short string identifying the database type (e.g. 'sqlite', 'postgres').
        db_url: the connection URL for the database.
        service_config: arbitrary service configuration dict.

    The constructor validates db_type against a small whitelist to avoid silent errors.
    """

    SUPPORTED_DB_TYPES = {"sqlite", "postgres", "mysql"}

    def __init__(self, db_type: str, db_url: str, service_config: dict):
        db_type = (db_type or "").strip().lower()
        if db_type not in self.SUPPORTED_DB_TYPES:
            raise ValueError(f"Unsupported db_type '{db_type}'. Supported: {sorted(self.SUPPORTED_DB_TYPES)}")

        self.db_type = db_type
        self.db_url = db_url
        self.service_config = service_config

    async def connect_to_db(self):
        # Map db_type to backend implementations. Keep imports local to provide
        # helpful error messages when optional dependencies are missing.
        backends = {
            "postgres": "CoreLogic.db_backends.postgres.PostgresBackend",
            # future extensions: 'sqlite': 'CoreLogic.db_backends.sqlite.SqliteBackend',
        }

        backend_path = backends.get(self.db_type)
        if backend_path is None:
            raise NotImplementedError(f"No backend implemented for db_type '{self.db_type}'")

        module_path, class_name = backend_path.rsplit('.', 1)

        try:
            module = __import__(module_path, fromlist=[class_name])
            BackendClass = getattr(module, class_name)
        except Exception as exc:
            raise ImportError(f"Failed to import backend for {self.db_type}: {exc}") from exc

        backend = BackendClass(self.db_url, self.service_config)


        # backend.connect() may be synchronous/blocking; run in a thread when
        # called from async code.
        try:
            conn = await asyncio.to_thread(backend.connect)
        except Exception as exc:
            raise RuntimeError(f"Failed to connect to {self.db_type} at {self.db_url}: {exc}") from exc

        return conn