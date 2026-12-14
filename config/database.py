import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    print("DATABASE_URL not found in environment variables")
    exit(1)

engine = create_engine(DATABASE_URL)

with engine.connect() as connection:
    connection.execute(text("SELECT 1"))

print("PostgreSQL database connected successfully!")