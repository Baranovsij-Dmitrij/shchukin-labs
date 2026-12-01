import os
import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Электронный дневник")


class Grade(BaseModel):
    student: str = Field(min_length=1)
    subject: str = Field(min_length=1)
    score: int = Field(ge=0, le=10, strict=True)


def connect():
    return psycopg.connect(host="db", dbname="grades", user="grades",
                           password=os.environ["POSTGRES_PASSWORD"])


@app.get("/health")
def health():
    with connect() as db:
        db.execute("SELECT id FROM grades LIMIT 1")
    return {"status": "ok"}


@app.post("/grades", status_code=201)
def add(grade: Grade):
    if not grade.student.strip() or not grade.subject.strip():
        raise HTTPException(422, "Пустое имя или предмет")
    with connect() as db:
        row = db.execute("INSERT INTO grades(student,subject,score) VALUES (%s,%s,%s) RETURNING id",
                         (grade.student.strip(), grade.subject.strip(), grade.score)).fetchone()
    return {"id": row[0]}


@app.get("/students/{student}/average")
def average(student: str):
    with connect() as db:
        value, count = db.execute("SELECT avg(score), count(*) FROM grades WHERE student=%s",
                                  (student,)).fetchone()
    return {"average": float(value) if count else None, "count": count}
