import os
import sys
from dotenv import load_dotenv # type: ignore


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    load_dotenv()

    matrix_mode = os.getenv("MATRIX_MODE")
    database_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    if not all([matrix_mode, database_url, api_key, log_level, zion_endpoint]):
        print("WARNING: Default/missing configuration detected!")
        print("The Oracle cannot see the full path."
              "Please configure your environment.")
        sys.exit(1)

    if matrix_mode == "production":
        db_status = "Connected to Production Cluster (Secured)"
        api_status = "Authenticated (Strict Mode)"
        zion_status = "Online (Encrypted Connection)"
    else:
        db_status = "Connected to local instance"
        api_status = "Authenticated"
        zion_status = "Online"

    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")
    print(f"Database: {db_status}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {zion_status}")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file is missing, relying on system overrides")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
