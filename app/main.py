
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# Serve static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=FileResponse)
def serve_index():
    return FileResponse(os.path.join("frontend", "index.html"))

@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return FileResponse(os.path.join("frontend", "favicon.ico"))
