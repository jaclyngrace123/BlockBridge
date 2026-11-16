import os
import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
DB = Path(os.environ.get('DATABASE_PATH', str(ROOT / 'data' / 'blockbridge.db')))

def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB, timeout=10)
    con.row_factory = sqlite3.Row
    return con

@asynccontextmanager
async def lifespan(app):
    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS blockers (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', requester TEXT NOT NULL, assignee TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Open', created_at TEXT NOT NULL, resolved_at TEXT)''')
        db.execute('''CREATE TABLE IF NOT EXISTS notifications (id INTEGER PRIMARY KEY AUTOINCREMENT, recipient TEXT NOT NULL, message TEXT NOT NULL, created_at TEXT NOT NULL)''')
    yield

app = FastAPI(title='BlockBridge', lifespan=lifespan)

class NewBlocker(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str = Field(default='', max_length=1000)
    requester: str = Field(min_length=1, max_length=60)
    assignee: str = Field(min_length=1, max_length=60)

class StatusChange(BaseModel):
    status: str

@app.get('/api/health')
def health():
    return {'status': 'ok'}

@app.get('/api/blockers')
def blockers():
    with connect() as db:
        return [dict(r) for r in db.execute('SELECT * FROM blockers ORDER BY id DESC')]

@app.post('/api/blockers', status_code=201)
def create(data: NewBlocker):
    now = datetime.now(timezone.utc).isoformat()
    with connect() as db:
        cur = db.execute('INSERT INTO blockers(title,description,requester,assignee,created_at) VALUES(?,?,?,?,?)', (data.title.strip(),data.description.strip(),data.requester.strip(),data.assignee.strip(),now))
        return dict(db.execute('SELECT * FROM blockers WHERE id=?',(cur.lastrowid,)).fetchone())

@app.patch('/api/blockers/{blocker_id}')
def change(blocker_id: int, data: StatusChange):
    if data.status not in ('Open','In Progress','Resolved'):
        raise HTTPException(400,'Invalid status')
    with connect() as db:
        old = db.execute('SELECT * FROM blockers WHERE id=?',(blocker_id,)).fetchone()
        if old is None:
            raise HTTPException(404,'Blocker not found')
        now = datetime.now(timezone.utc).isoformat() if data.status=='Resolved' and old['status']!='Resolved' else old['resolved_at']
        if data.status!='Resolved': now = None
        db.execute('UPDATE blockers SET status=?,resolved_at=? WHERE id=?',(data.status,now,blocker_id))
        if data.status=='Resolved' and old['status']!='Resolved':
            db.execute('INSERT INTO notifications(recipient,message,created_at) VALUES(?,?,?)',(old['requester'],f"{old['title']} was resolved by {old['assignee']}",datetime.now(timezone.utc).isoformat()))
        return dict(db.execute('SELECT * FROM blockers WHERE id=?',(blocker_id,)).fetchone())

@app.get('/api/notifications')
def notifications():
    with connect() as db:
        return [dict(r) for r in db.execute('SELECT * FROM notifications ORDER BY id DESC LIMIT 30')]

@app.get('/')
def index():
    return FileResponse(ROOT/'frontend'/'index.html')
