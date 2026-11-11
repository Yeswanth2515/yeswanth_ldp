
import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from langchain_community.utilities import SQLDatabase

load_dotenv()

# Locate the TiDB Cloud CA certificate.
CA_CERTIFICATE = Path(__file__).resolve().parent / "isrgrootx1.pem"


@lru_cache(maxsize=1)
def get_database():
    """
    Initialize the SQLAlchemy engine and LangChain SQLDatabase
    only when the chatbot first needs database access.
    """

    required_variables = [
        "DB_HOST",
        "DB_USER",
        "DB_PASSWORD",
        "DB_NAME",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise RuntimeError(
            "Missing database environment variables: "
            + ", ".join(missing_variables)
        )

    if not CA_CERTIFICATE.exists():
        raise FileNotFoundError(
            f"TiDB CA certificate not found: {CA_CERTIFICATE}"
        )

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "4000")),
        database=os.getenv("DB_NAME", "retail_store_db"),
    )

    engine = create_engine(
        connection_url,
        connect_args={
            "ssl": {
                "ca": str(CA_CERTIFICATE),
            }
        },
        pool_pre_ping=True,
    )

    return SQLDatabase(engine)


class LazySQLDatabase:
    """
    A lightweight proxy that initializes SQLDatabase
    only when a database operation is requested.
    """

    def run(self, *args, **kwargs):
        return get_database().run(*args, **kwargs)

    def get_table_info(self, *args, **kwargs):
        return get_database().get_table_info(*args, **kwargs)

    def get_usable_table_names(self, *args, **kwargs):
        return get_database().get_usable_table_names(*args, **kwargs)


# Existing chatbot imports can continue using `db`.
db = LazySQLDatabase()


def get_database_schema() -> str:
    return get_database().get_table_info()
