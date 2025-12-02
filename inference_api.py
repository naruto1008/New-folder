import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BlipProcessor, BlipForConditionalGeneration
from peft import PeftModel
from pymongo import MongoClient
import shutil
from pypdf import PdfReader
from typing import List
from PIL import Image
import datetime

MODEL_DIR = os.environ.get("MODEL_DIR", "models/lora-finetuned")
BASE_MODEL = os.environ.get("BASE_MODEL", "TinyLlama/TinyLlama-1.1B-Chat-v1.0")
device = "cuda" if torch.cuda.is_available() else "cpu"
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB Setup
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
    db = client["llm_app"]
    chats_collection = db["chats"]
    files_collection = db["files"]
    # Check connection
    client.server_info()
    print("Connected to MongoDB")
except Exception as e:
    print(f"Warning: Could not connect to MongoDB. Features requiring DB will fail. Error: {e}")
    db = None

# Ensure upload directory exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class Request(BaseModel):
    prompt: str
    system_prompt: str = "You are a helpful AI assistant. Answer concisely."
    max_new_tokens: int = 64 # Reduced from 128 for speed
    temperature: float = 0.7
    top_p: float = 0.9
    top_k: int = 50
    repetition_penalty: float = 1.1
    session_id: str = "default"

@app.on_event("startup")
def load_models():
    global tokenizer, model, blip_processor, blip_model
    
    print("Loading TinyLlama...")
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, use_fast=False)
        base = AutoModelForCausalLM.from_pretrained(
            BASE_MODEL,
            load_in_4bit=True, 
            device_map="auto",
        )
        model = PeftModel.from_pretrained(base, MODEL_DIR)
        model.eval()
        print(f"Model loaded on {device}")
    except Exception as e:
        print(f"Error loading model: {e}")

    print("Loading BLIP (Vision)...")
    try:
        blip_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        blip_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
        blip_model.eval()
    except Exception as e:
        print(f"Error loading BLIP: {e}")

# ... (rest of file)

@app.post("/generate")
def generate(req: Request):
    try:
        print(f"Received request: {req.prompt[:50]}...")
        start_time = datetime.datetime.now()

        # 1. Build Context from History
        context_str = ""
        if db is not None:
            # Fetch last 10 messages for this session, sorted by time
            # Note: We sort by timestamp ascending to preserve conversation order
            history = list(chats_collection.find(
                {"session_id": req.session_id}, 
                {"_id": 0, "role": 1, "content": 1}
            ).sort("timestamp", -1).limit(10))
            
            history.reverse() # Reverse to get chronological order (oldest first)

            for msg in history:
                role_tag = "<|user|>" if msg["role"] == "user" else "<|assistant|>"
                context_str += f"{role_tag}\n{msg['content']}</s>\n"

        # 2. Construct Full Prompt
        formatted_prompt = f"<|system|>\n{req.system_prompt}</s>\n{context_str}<|user|>\n{req.prompt}</s>\n<|assistant|>\n"

        # Save user message to DB (AFTER building prompt, but BEFORE generating)
        if db is not None:
            chats_collection.insert_one({
                "role": "user", 
                "content": req.prompt, 
                "timestamp": datetime.datetime.utcnow(),
                "session_id": req.session_id
            })

        # 3. Generate
        print("Tokenizing...")
        tok = tokenizer(formatted_prompt, return_tensors="pt").to(device)
        
        input_length = tok.input_ids.shape[1]
        if input_length > 1800:
            print(f"Warning: Prompt length {input_length} is close to limit.")

        print("Generating...")
        with torch.no_grad():
            out = model.generate(
                **tok, 
                max_new_tokens=req.max_new_tokens, 
                temperature=req.temperature,
                do_sample=True,
                top_p=req.top_p,
                top_k=req.top_k,
                repetition_penalty=req.repetition_penalty
            )
        
        print("Decoding...")
        # 4. Decode Response
        full_text = tokenizer.decode(out[0], skip_special_tokens=False)
        
        if "<|assistant|>" in full_text:
            # Split by the LAST assistant tag to get the newest response
            text = full_text.split("<|assistant|>")[-1].replace("</s>", "").strip()
        else:
            text = tokenizer.decode(out[0], skip_special_tokens=True)

        end_time = datetime.datetime.now()
        print(f"Generation took: {(end_time - start_time).total_seconds()}s")

        # Save AI response to DB
        if db is not None:
            chats_collection.insert_one({
                "role": "ai", 
                "content": text, 
                "timestamp": datetime.datetime.utcnow(),
                "session_id": req.session_id
            })

        return {"generated_text": text}

    except Exception as e:
        print(f"Error during generation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    if db is None:
        return []
    # Return last 50 messages, newest last
    chats = list(chats_collection.find({}, {"_id": 0}).sort("timestamp", 1).limit(50))
    return chats

@app.delete("/history")
def clear_history():
    if db is not None:
        chats_collection.delete_many({})
    return {"status": "cleared"}
