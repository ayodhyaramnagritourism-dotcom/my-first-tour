from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import sqlite3
import hashlib
from contextlib import asynccontextmanager

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB connection
def get_db():
    conn = sqlite3.connect("test.db")
    conn.row_factory = sqlite3.Row
    return conn

# Models
class UserSignup(BaseModel):
    name: str
    email: str
    phone: str
    password: str

class UserLogin(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    password: str

class Booking(BaseModel):
    destination: str
    date: str
    guests: int

class Destination(BaseModel):
    name: str
    description: str
    image_url: Optional[str] = None

# Lifespan for startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            phone TEXT UNIQUE,
            password TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination TEXT,
            date TEXT,
            guests INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS destinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT,
            image_url TEXT
        )
    """)

    conn.commit()
    conn.close()
    yield

app = FastAPI(lifespan=lifespan)

# Signup
@app.post("/signup")
def signup(user: UserSignup):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE email = ? OR phone = ?", (user.email, user.phone))
    if cursor.fetchone():
        raise HTTPException(status_code=400, detail="User already exists")

    hashed = hashlib.sha256(user.password.encode()).hexdigest()

    cursor.execute(
        "INSERT INTO users (name, email, phone, password) VALUES (?, ?, ?, ?)",
        (user.name, user.email, user.phone, hashed)
    )

    conn.commit()
    conn.close()

    return {"message": "Signup successful"}

# Login
@app.post("/login")
def login(user: UserLogin):
    conn = get_db()
    cursor = conn.cursor()

    hashed = hashlib.sha256(user.password.encode()).hexdigest()

    if user.email:
        cursor.execute("SELECT id FROM users WHERE email=? AND password=?", (user.email, hashed))
    elif user.phone:
        cursor.execute("SELECT id FROM users WHERE phone=? AND password=?", (user.phone, hashed))
    else:
        raise HTTPException(status_code=400, detail="Provide email or phone")

    if cursor.fetchone():
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

# Booking
@app.post("/book")
def book(b: Booking):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO bookings (destination, date, guests) VALUES (?, ?, ?)",
        (b.destination, b.date, b.guests)
    )

    conn.commit()
    conn.close()

    return {"message": "Booked"}

# Save destination
@app.post("/save-destination")
def save_dest(d: Destination):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO destinations (name, description, image_url) VALUES (?, ?, ?)",
        (d.name, d.description, d.image_url)
    )

    conn.commit()
    conn.close()

    return {"message": "Saved"}

# Get destinations
@app.get("/destinations")
def get_dest():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM destinations")
    data = cursor.fetchall()

    return [dict(row) for row in data]

# Root
@app.get("/")
def root():
    return {"message": "API running"}