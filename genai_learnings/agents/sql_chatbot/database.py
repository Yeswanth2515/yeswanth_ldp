
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from langchain_community.utilities import SQLDatabase

load_dotenv()

# Read database configuration from environment variables.
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "4000")),
    database=os.getenv("DB_NAME", "retail_store_db"),
)

# Verify the TiDB Cloud server certificate using the downloaded CA certificate.
ca_certificate = Path(__file__).resolve().parent / "isrgrootx1.pem"

if not ca_certificate.exists():
    raise FileNotFoundError(
        f"TiDB CA certificate not found: {ca_certificate}"
    )

engine = create_engine(
    connection_url,
    connect_args={
        "ssl": {
            "ca": str(ca_certificate),
        }
    },
    pool_pre_ping=True,
)

db = SQLDatabase(engine)


def get_database_schema() -> str:
    return db.get_table_info()
