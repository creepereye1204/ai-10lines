# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["ollama>=0.5"]
# ///
import sys
from pathlib import Path
from urllib.request import Request, urlopen
import ollama

sample = Path("data/sample.jpg")
path = Path(sys.argv[1]) if len(sys.argv) > 1 else sample
if path == sample and not path.exists():
    url = "https://upload.wikimedia.org/wikipedia/commons/7/7f/Labradorpuppy.jpg"
    try:
        sample.parent.mkdir(exist_ok=True)
        with urlopen(Request(url, headers={"User-Agent": "ai-10lines/1.0 (educational demo)"}), timeout=15) as response:
            sample.write_bytes(response.read())
    except OSError:
        sys.exit(f"샘플 다운로드 실패: 인터넷 연결을 확인하거나 {sample} 파일을 직접 넣어 주세요.")
if not path.is_file():
    sys.exit(f"파일을 찾을 수 없습니다: {path}")

try:
    prompt = "이 사진을 한 문장으로 설명해줘"
    message = {"role": "user", "content": prompt, "images": [path]}
    print(ollama.chat("gemma3:4b", [message]).message.content)
except (ConnectionError, ollama.ResponseError):
    sys.exit("이미지 확인 후 ollama serve 실행, 다른 터미널에서 ollama pull gemma3:4b")
except OSError:
    sys.exit(f"이미지를 읽을 수 없습니다: {path}")
