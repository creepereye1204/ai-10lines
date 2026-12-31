# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["faster-whisper", "ctranslate2", "av<19"]  # faster-whisper 1.2.1 breaks on PyAV 19
# ///
import sys
from pathlib import Path
from urllib.request import Request, urlopen
import ctranslate2
from faster_whisper import WhisperModel

sample = Path("data/sample.wav")
path = Path(sys.argv[1]) if len(sys.argv) > 1 else sample
if path == sample and not path.exists():
    url = "https://upload.wikimedia.org/wikipedia/commons/c/c2/The_English_word_EXAMPLE.wav"
    try:
        sample.parent.mkdir(exist_ok=True)
        with urlopen(Request(url, headers={"User-Agent": "ai-10lines/1.0 (educational demo)"}), timeout=15) as response:
            sample.write_bytes(response.read())
    except OSError:
        sys.exit(f"샘플 다운로드 실패: 인터넷 연결을 확인하거나 {sample} 파일을 직접 넣어 주세요.")
if not path.is_file():
    sys.exit(f"파일을 찾을 수 없습니다: {path}")

try:
    language = "en" if path == sample else None
    try:  # GPU first; fall back to CPU when CUDA 12 libraries are missing
        if ctranslate2.get_cuda_device_count() == 0:
            raise RuntimeError("no CUDA device")
        segments, _ = WhisperModel("small", device="cuda", compute_type="float16").transcribe(str(path), language=language)
        segments = list(segments)
    except RuntimeError:
        segments, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(str(path), language=language)
    for segment in segments:
        print(f"[{segment.start:.2f}–{segment.end:.2f}s] {segment.text.strip()}", flush=True)
except Exception as e:
    sys.exit(f"실패: {e}\n오디오 파일, 모델 다운로드 연결과 GPU 사용 시 CUDA/cuDNN 설치를 확인하세요.")
