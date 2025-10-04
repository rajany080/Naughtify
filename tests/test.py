from CoreLogic.core import Naughtify


def test_naughtify_initialization():
    naughtify_instance = Naughtify(db_type="sqlite", db_url="sqlite:///:memory:", service_config={"key": "value"})
    assert naughtify_instance.db_url == "sqlite:///:memory:"
    assert naughtify_instance.service_config == {"key": "value"}
    assert naughtify_instance.db_type == "sqlite"

