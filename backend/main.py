from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
import os
import requests
from database import Base, engine, get_db, User
import auth
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

# -------------------- Pydantic Schemas --------------------
class UserBase(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TranslationRequest(BaseModel):
    direction: str
    text: str

class TranslationResponse(BaseModel):
    source_text: str
    translated_text: str
    direction: str

# -------------------- FastAPI App --------------------
app = FastAPI(title="TalAItTranslator API")

# -------------------- CORS Setup --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables if not exist
Base.metadata.create_all(bind=engine)

DbDep = Depends(get_db)
UserDep = Depends(auth.get_current_user)

HF_TOKEN = os.getenv("HF_TOKEN")
HF_MODELS = {
    "fr-en": "https://router.huggingface.co/hf-inference/models/Helsinki-NLP/opus-mt-fr-en",
    "en-fr": "https://router.huggingface.co/hf-inference/models/Helsinki-NLP/opus-mt-en-fr",
}

# -------------------- Routes --------------------
@app.get("/")
def root():
    return {"message": "Welcome to TalAItTranslator API"}

# 1. Register
@app.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserBase, db: Session = DbDep):
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    hashed = auth.get_password_hash(user_data.password)
    db_user = User(username=user_data.username, password_hash=hashed)
    db.add(db_user)
    db.commit()
    return {"message": "Registration successful"}

# 2. Login
@app.post("/login", response_model=Token)
def login(user_data: UserBase, db: Session = DbDep):
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user or not auth.verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    token = auth.create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

# 3. Translate
@app.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest, username: str = UserDep):
    model_url = HF_MODELS.get(request.direction)
    if not model_url:
        raise HTTPException(400, "Invalid translation direction")

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": request.text}

    try:
        response = requests.post(model_url, headers=headers, json=payload, timeout=30)
        data = response.json()

        if isinstance(data, list):
            translated_text = data[0].get("translation_text", "")
        elif isinstance(data, dict) and "outputs" in data:
            translated_text = data["outputs"][0].get("translation_text", "")
        else:
            raise HTTPException(500, "Invalid response from Hugging Face")

    except Exception:
        raise HTTPException(500, "Error calling Hugging Face API")

    return {
        "source_text": request.text,
        "translated_text": translated_text,
        "direction": request.direction
    }
