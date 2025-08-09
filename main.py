from fastapi import FastAPI
from pydantic import BaseModel
import subprocess

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
def generate_text(data: PromptRequest):
    result = subprocess.run(
        ["ollama", "run", "llama3", data.prompt],
        capture_output=True,
        text=True
    )
    return {"response": result.stdout.strip()}
