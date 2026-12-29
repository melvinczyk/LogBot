from pathlib import Path
from ollama import chat
from ollama import ChatResponse


stream = chat(
    model='qwen3.5:4b',
    messages=[{'role':'user','content':'hey'}],
    stream=True,
    think=False
)

for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)

log_dir = Path("./logs")

