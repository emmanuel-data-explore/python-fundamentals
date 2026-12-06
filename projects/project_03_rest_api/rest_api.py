"""
Project 03 - REST API (FastAPI + Pydantic)
------------------------------------------
A clean CRUD Notes/Todo REST API with automatic interactive docs at /docs.
Install: pip install fastapi uvicorn pydantic
Run:     uvicorn rest_api:app --reload
Open:    http://127.0.0.1:8000/docs
"""

try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel
except ImportError:
    print("Missing packages! Run: pip install fastapi uvicorn pydantic")
    raise SystemExit(1)

app = FastAPI(title="Simple Notes API", version="1.0.0")


class NoteCreate(BaseModel):
    title: str
    done: bool = False


class Note(NoteCreate):
    id: int


notes_db: list[Note] = [
    Note(id=1, title="Learn FastAPI", done=True),
    Note(id=2, title="Build REST API", done=False),
]


@app.get("/")
def home():
    return {"message": "Welcome to Simple Notes API! Visit /docs to test."}


@app.get("/notes", response_model=list[Note])
def get_notes():
    return notes_db


@app.post("/notes", response_model=Note, status_code=201)
def create_note(payload: NoteCreate):
    new_id = max((n.id for n in notes_db), default=0) + 1
    note = Note(id=new_id, title=payload.title, done=payload.done)
    notes_db.append(note)
    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for index, note in enumerate(notes_db):
        if note.id == note_id:
            notes_db.pop(index)
            return {"deleted": note_id}
    raise HTTPException(status_code=404, detail="Note not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("rest_api:app", host="127.0.0.1", port=8000, reload=True)
