# /// script
# requires-python = ">=3.11"
# dependencies = ["ollama>=0.5", "numpy"]
# ///
import sys
from pathlib import Path
import numpy as np
import ollama

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/sample.txt")
question = " ".join(sys.argv[2:]) or "재택근무는 일주일에 며칠까지 가능하고 언제까지 신청해야 하나요?"
try:
    lines = [s for s in path.read_text(encoding="utf-8").splitlines() if s.strip()]
    if not lines:
        sys.exit("문서에 내용을 입력하세요.")
    # Ollama embed 결과는 단위 벡터라서 내적이 코사인 유사도입니다.
    vectors = np.array(ollama.embed("embeddinggemma", [question, *lines]).embeddings)
    scores = vectors[1:] @ vectors[0]
    context = "\n".join(lines[i] for i in scores.argsort()[::-1][:3])
    print(f"질문: {question}\n검색 결과:\n{context}\n", flush=True)
    prompt = f"다음 근거만 사용해 한국어로 짧게 답하세요.\n{context}\n질문: {question}"
    print("답변:", ollama.generate("qwen3:1.7b", prompt, think=False).response)
except (ConnectionError, ollama.ResponseError):
    sys.exit("ollama serve 실행 후 다른 터미널에서 ollama pull embeddinggemma && ollama pull qwen3:1.7b")
except (OSError, UnicodeError):
    sys.exit(f"UTF-8 문서를 확인하세요: {path}")
