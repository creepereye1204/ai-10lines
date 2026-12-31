# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["rembg[cpu]"]
# ///
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from rembg import remove, new_session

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
    output = Path("out") / f"{path.stem}_nobg.png"
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(remove(path.read_bytes(), session=new_session("isnet-general-use")))
    print(output)
except Exception as e:
    sys.exit(f"실패: {e}\n이미지 경로, 출력 권한과 isnet 모델 다운로드 연결을 확인하세요.")
