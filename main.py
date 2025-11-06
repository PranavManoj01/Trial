import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageEnhance




 

# 1. Logging Setup (Commit 2)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(_name_)


app = FastAPI(
    title="Smart Image Processing API",
    description="Analyze, enhance, and transform images with quality metrics",
    version="2.0.0"
)

# 3. CORS Middleware (Commit 1)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Create uploads directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)