import json
from pathlib import Path

import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")  # OpenAI's real tokenizer, used here as a stand-in

BASE_DIR = Path(__file__).resolve().parent

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

file_paths = {
    "sentence": BASE_DIR / "task1_file/sentence.txt",
    "paragraph": BASE_DIR / "task1_file/paragraph.txt",
    "mandarin": BASE_DIR / "task1_file/mandarin.txt",
    "code": BASE_DIR / "task1_file/functions.py",
    "json_obj": BASE_DIR / "task1_file/info.json",
}

inputs = {}
for name, path in file_paths.items():
    raw = read_file(path)
    if path.suffix == ".json":
        # Re-serialize so token counting reflects the same text
        # the model would actually see if passed the parsed object
        raw = json.dumps(json.loads(raw))
    inputs[name] = raw

for name, text in inputs.items():
    tokens = encoding.encode(text)
    char_count = len(text)
    token_count = len(tokens)
    ratio = char_count / token_count if token_count else 0
    print(f"{name}: {char_count} chars, {token_count} tokens, {ratio:.2f} chars/token")
