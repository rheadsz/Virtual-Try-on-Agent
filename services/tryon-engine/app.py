#main fast api app
from unittest import result
from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles
from uuid import uuid4
import shutil
import os
app = FastAPI()

#gives permission for anyone will url to be able tp view pictures inside static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

#test route
@app.get("/ping")
async def ping():
    return{"message": "pong"}

@app.post("/tryon")
async def tryon(user_image: UploadFile = File(...),
cloth_image: UploadFile = File(...)):

    user_filename = f"user_{uuid4().hex}.png"
    cloth_filename = f"cloth_{uuid4().hex}.png"

    user_path = os.path.join("static/uploads", user_filename)
    cloth_path = os.path.join("static/uploads",cloth_filename)

    with open(user_path, "wb") as f:
        shutil.copyfileobj(user_image.file,f)

    with open(cloth_path, "wb") as f:
        shutil.copyfileobj(cloth_image.file,f)

    result_filename = f"tryon_{uuid4().hex}.png"

    result_path = os.path.join("static/results",result_filename)
    shutil.copy(user_path, result_path)
    return {"message": "Images uploaded",
    "user_filename": user_filename,
    "cloth_filename": cloth_filename,
    "result_url": f"/static/results/{result_filename}"}

#.FILENAME - GIVES NAME OF THE FILE
#.FILE - GIVES THE FILE ITSELF
#CONTENT_TYPE - TELLS WHAT KIND OF CONTENT IT IS