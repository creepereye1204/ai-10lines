# /// script
# requires-python = ">=3.11"
# dependencies = ["ollama>=0.5"]
# ///
import sys
import ollama

prompt = " ".join(sys.argv[1:]) or "고양이가 쓴 사직서를 한국어로 세 줄만 써줘."
messages = [{"role": "user", "content": prompt}]
try:
    for chunk in ollama.chat("qwen3:1.7b", messages, stream=True, think=False):
        print(chunk.message.content, end="", flush=True)
    print()
except (ConnectionError, ollama.ResponseError):
    sys.exit("Ollama 확인: ollama serve 실행 후 다른 터미널에서 ollama pull qwen3:1.7b")
