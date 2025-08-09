# llama_test.py
import subprocess
import json

prompt = "Write a short poem about galaxies in 3 lines."

# Call Ollama's API
result = subprocess.run(
    ["ollama", "run", "llama3", prompt],
    capture_output=True,
    text=True
)

print(result.stdout)
