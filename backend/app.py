"""Local campus survey API backed by SQLite."""
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Campus Survey")
DATABASE = Path(__file__).with_name("surveys.sqlite3")


class Survey(BaseModel):
    firstName: str = Field(min_length=1)
    lastName: str = Field(min_length=1)
    streetAddress: str
    city: str
    state: str
    zip: str | int
    telephoneNumber: str
    email: str
    dateOfSurvey: str
    likedMost: list[str] = Field(min_length=1)
    sourceOfInterest: str = Field(min_length=1)
    likelihood: str = Field(min_length=1)
    comments: str = ""


def connect():
    db = sqlite3.connect(DATABASE)
    db.execute("CREATE TABLE IF NOT EXISTS surveys (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
    return db


@app.get("/api/surveys")
def surveys():
    with closing(connect()) as db:
        return [dict(json.loads(payload), surveyId=key)
                for key, payload in db.execute("SELECT id, payload FROM surveys ORDER BY id")]


@app.post("/api/surveys", status_code=201)
def create(survey: Survey):
    with closing(connect()) as db, db:
        row = db.execute("INSERT INTO surveys(payload) VALUES (?)", (survey.model_dump_json(),))
        return dict(survey.model_dump(), surveyId=row.lastrowid)


@app.put("/api/surveys/{survey_id}")
def update(survey_id: int, survey: Survey):
    with closing(connect()) as db, db:
        row = db.execute("UPDATE surveys SET payload=? WHERE id=?", (survey.model_dump_json(), survey_id))
        if not row.rowcount:
            raise HTTPException(404, "Survey not found")
        return dict(survey.model_dump(), surveyId=survey_id)


@app.delete("/api/surveys/{survey_id}", status_code=204)
def delete(survey_id: int):
    with closing(connect()) as db, db:
        if not db.execute("DELETE FROM surveys WHERE id=?", (survey_id,)).rowcount:
            raise HTTPException(404, "Survey not found")
    return Response(status_code=204)
