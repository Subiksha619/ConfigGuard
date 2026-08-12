import json


def validate_config(config):
    errors = []
    warnings = []

    required_fields = [
        "app_name",
        "port",
        "environment",
        "database_url"
    ]

    for field in required_fields:
        if field not in config:
            errors.append(f"{field} is missing")
        elif config[field] == "":
            errors.append(f"{field} cannot be empty")

    if "port" in config:
        if not isinstance(config["port"], int):
            errors.append("Port must be a number")
        elif config["port"] < 1 or config["port"] > 65535:
            errors.append("Port must be between 1 and 65535")

    if "environment" in config:
        allowed_environments = [
            "development",
            "testing",
            "production"
        ]

        if config["environment"] not in allowed_environments:
            errors.append(
                "Environment must be development, testing, or production"
            )

    if "database_url" in config:
        if "localhost" in str(config["database_url"]):
            warnings.append("Database is using localhost")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }


if __name__ == "__main__":

    try:
        with open("config.json", "r") as file:
            config = json.load(file)

        result = validate_config(config)

        print("\n===== ConfigGuard Validation =====")

        if result["valid"]:
            print("STATUS: VALID")
        else:
            print("STATUS: INVALID")

        print("\nErrors:")
        if result["errors"]:
            for error in result["errors"]:
                print("-", error)
        else:
            print("None")

        print("\nWarnings:")
        if result["warnings"]:
            for warning in result["warnings"]:
                print("-", warning)
        else:
            print("None")

    except FileNotFoundError:
        print("ERROR: config.json not found")

    except json.JSONDecodeError:
        print("ERROR: Invalid JSON format")