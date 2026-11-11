
import os
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from langchain_community.utilities import SQLDatabase

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME", "retail_store_db"),
)

engine = create_engine(connection_url)

db = SQLDatabase(engine)


def get_database_schema() -> str:
    return db.get_table_info()
