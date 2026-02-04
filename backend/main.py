from fastapi import FastAPI, UploadFile, File
from PIL import Image
import pytesseract
import tempfile

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Backend is running"}

@app.post("/process")
async def process_image(file: UploadFile = File(...)):
    temp = tempfile.NamedTemporaryFile(delete=False)
    temp.write(await file.read())

    text = pytesseract.image_to_string(
        Image.open(temp.name), lang="hin"
    )

    return {"text": text}
