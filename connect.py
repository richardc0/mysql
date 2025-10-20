import os
import pymysql
import sys
from google.cloud.sql.connector import Connector

# --- Configuration ---
# You MUST replace these placeholder values with your actual Cloud SQL credentials.
# The instance connection name looks like: 'project-id:region:instance-name'
INSTANCE_CONNECTION_NAME = "gcp-connection"
DB_USER = "user"
DB_PASS = "password"
DB_NAME = "db-name" # e.g., 'test_db'
# ---------------------

def connect_with_connector() -> pymysql.connections.Connection:
    """
    Connects to the Cloud SQL database instance using the Cloud SQL Python Connector.
    Since this script is run in Cloud Shell, the connector uses the built-in
    gcloud authentication for secure connection tunneling.
    """
    try:
        print("Initializing Cloud SQL Connector...")
        # Initialize the Connector object
        connector = Connector()

        # Create a connection object
        conn: pymysql.connections.Connection = connector.connect(
            INSTANCE_CONNECTION_NAME,
            "pymysql", # The database driver library name
            user=DB_USER,
            password=DB_PASS,
            db=DB_NAME,
            # Enable auto_batch for better performance if needed, but not strictly required
            autocommit=True
        )
        print("Connection successful.")
        return conn

    except Exception as e:
        print(f"Error establishing connection: {e}", file=sys.stderr)
        # Exit if connection fails
        sys.exit(1)


def run_query(conn: pymysql.connections.Connection):
    """
    Runs a simple query to fetch the MySQL server version.
    """
    try:
        with conn.cursor() as cursor:
            # Simple query to test the connection
            query = "SELECT VERSION();"
            cursor.execute(query)

            # Fetch the result
            result = cursor.fetchone()
            if result:
                print(f"\nSuccessfully connected to MySQL!")
                print(f"Database Version: {result[0]}")
            else:
                print("Query executed, but no version information returned.")

    except Exception as e:
        print(f"Error during query execution: {e}", file=sys.stderr)
        conn.close()
        sys.exit(1)


if __name__ == "__main__":
    # 1. Establish the connection using the connector
    db_connection = connect_with_connector()

    # 2. Run a sample query
    run_query(db_connection)

    # 3. Close the connection
    db_connection.close()
    print("\nConnection closed successfully.")
