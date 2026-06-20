from fastapi import FastAPI, HTTPException
from database import SessionLocal
from models import TaskDB, UserDB
from passlib.context import CryptContext

app = FastAPI()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    return SessionLocal()


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "Task Manager API running"}


# ---------------- TASK APIs ----------------
@app.get("/tasks")
def get_tasks():
    db = get_db()
    return db.query(TaskDB).all()


@app.post("/add-task")
def add_task(task: str):
    db = get_db()

    new_task = TaskDB(task=task)
    db.add(new_task)
    db.commit()

    return {"message": "Task added"}


@app.put("/mark-done")
def mark_done(task: str):
    db = get_db()

    t = db.query(TaskDB).filter(TaskDB.task == task).first()

    if not t:
        raise HTTPException(status_code=404, detail="Task not found")

    t.status = "Done"
    db.commit()

    return {"message": "Updated"}


@app.delete("/delete-task")
def delete_task(task: str):
    db = get_db()

    t = db.query(TaskDB).filter(TaskDB.task == task).first()

    if not t:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(t)
    db.commit()

    return {"message": "Deleted"}


# ---------------- AUTH ----------------
@app.post("/register")
def register(username: str, password: str):
    db = get_db()

    existing = db.query(UserDB).filter(UserDB.username == username).first()
    if existing:
        raise HTTPException(status_code=400, detail="User exists")

    hashed = hash_password(password)

    user = UserDB(username=username, password=hashed)
    db.add(user)
    db.commit()

    return {"message": "User registered"}


@app.post("/login")
def login(username: str, password: str):
    db = get_db()

    user = db.query(UserDB).filter(UserDB.username == username).first()

    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"message": "Login successful"}