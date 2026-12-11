import os
from contextlib import asynccontextmanager

import psycopg2
import redis
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:postgres@db:5432/appdb"
)
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))


def get_db_connection():
    return psycopg2.connect(DATABASE_URL)


def get_redis_client():
    return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS items (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL
                );
                """
            )
        conn.commit()
    yield


app = FastAPI(title="DevOps Portfolio App", lifespan=lifespan)


class ItemCreate(BaseModel):
    name: str


@app.get("/health")
def health_check():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        r = get_redis_client()
        r.ping()
        return {"status": "ok", "postgres": "connected", "redis": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Service unhealthy: {exc}")


@app.get("/visits")
def count_visit():
    r = get_redis_client()
    visits = r.incr("visits")
    return {"visits": visits}


@app.post("/items", status_code=201)
def create_item(item: ItemCreate):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO items (name) VALUES (%s) RETURNING id, name;",
                (item.name,),
            )
            row = cur.fetchone()
        conn.commit()
    return {"id": row[0], "name": row[1]}


@app.get("/items")
def list_items():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name FROM items ORDER BY id;")
            rows = cur.fetchall()
    return [{"id": r[0], "name": r[1]} for r in rows]