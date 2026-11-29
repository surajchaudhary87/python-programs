
import os
from pathlib import Path
from dotenv import load_dotenv


# Find the project root and load its .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(ENV_FILE)


def show_configuration():
    app_name = os.getenv("APP_NAME", "My Python App")
    environment = os.getenv("ENVIRONMENT", "Development")
    debug_value = os.getenv("DEBUG", "False")

    debug_mode = debug_value.lower() in ("true", "1", "yes")

    print("\n===== APPLICATION CONFIGURATION =====")
    print("Application Name:", app_name)
    print("Environment:", environment)
    print("Debug Mode:", debug_mode)

    api_key = os.getenv("API_KEY")

    if api_key:
        print("API Key: Configured")
    else:
        print("API Key: Not configured")


def main():
    print("Environment Configuration Manager")
    show_configuration()


if __name__ == "__main__":
    main()
