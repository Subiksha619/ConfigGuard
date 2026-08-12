from validator import validate_config


def test_valid_config():
    config = {
        "app_name": "TestApp",
        "port": 8080,
        "environment": "production",
        "database_url": "mysql://localhost/testdb"
    }

    result = validate_config(config)

    assert result["valid"] is True


def test_invalid_port():
    config = {
        "app_name": "TestApp",
        "port": 70000,
        "environment": "production",
        "database_url": "mysql://localhost/testdb"
    }

    result = validate_config(config)

    assert result["valid"] is False
    assert "Port must be between 1 and 65535" in result["errors"]


def test_invalid_environment():
    config = {
        "app_name": "TestApp",
        "port": 8080,
        "environment": "staging",
        "database_url": "mysql://localhost/testdb"
    }

    result = validate_config(config)

    assert result["valid"] is False