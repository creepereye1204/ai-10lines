# ai-10lines

Five tiny AI demos, each in one Python file.

핵심 코드 10줄 안팎으로 로컬 AI를 실행하고 터미널과 이미지로 결과를 확인하세요.

## 준비

[uv](https://docs.astral.sh/uv/)를 설치하고 저장소 루트에서 실행하세요. 각 파일의 인라인 메타데이터를 읽어 uv가 의존성을 준비합니다.

01·02·05는 [Ollama](https://ollama.com/)가 필요합니다. 서버가 꺼져 있으면 `ollama serve`를 실행하고 다른 터미널에서 필요한 모델을 받으세요. 원격 서버는 `OLLAMA_HOST`로 지정합니다.

```sh
ollama pull qwen3:1.7b    # 01, 02
ollama pull embeddinggemma # 02
ollama pull gemma3:4b     # 05
```

첫 실행에는 인터넷 연결이 필요하며 패키지와 모델 다운로드로 30초를 넘길 수 있습니다. 촬영 전에 한 번씩 실행하세요. 04는 NVIDIA GPU와 CUDA 12 라이브러리가 있으면 GPU로, 없으면 자동으로 CPU로 실행합니다. 03은 첫 실행 때 배경 제거 모델(약 170MB)을 내려받습니다.

| 예제 | 실행 | 화면에 보이는 결과 |
| --- | --- | --- |
| 로컬 대화 | `uv run 01_local_llm.py` | 고양이의 사직서가 실시간으로 출력됩니다. |
| 문서 검색과 답변 | `uv run 02_rag_10_lines.py` | 사내 규정에서 찾은 세 줄과 재택근무 답변이 나옵니다. |
| 배경 제거 | `uv run 03_remove_background.py` | 출력된 `out/sample_nobg.png`를 열면 배경이 투명합니다. |
| 음성 인식 | `uv run 04_speech_to_text.py` | 발화 시간과 영어 단어가 표시됩니다. |
| 이미지 설명 | `uv run 05_describe_image.py` | 강아지 사진을 한국어 한 문장으로 설명합니다. |

01은 뒤에 원하는 질문을, 03~05는 파일 경로를 붙이세요. 02는 UTF-8 문서의 각 줄을 검색합니다. 예를 들어 `uv run 02_rag_10_lines.py data/sample.txt "연차는 며칠인가요?"`로 질문을 바꿀 수 있습니다.

## 라이선스

코드는 [MIT](LICENSE)입니다. 기본 파일이 없으면 Wikimedia Commons에서 다음 CC0 1.0 퍼블릭 도메인 샘플을 내려받습니다.

- 03·05 사진 [Labradorpuppy.jpg](https://commons.wikimedia.org/wiki/File:Labradorpuppy.jpg)
- 04 음성 [The English word EXAMPLE.wav](https://commons.wikimedia.org/wiki/File:The_English_word_EXAMPLE.wav)
