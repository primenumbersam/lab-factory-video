import asyncio
from pathlib import Path
import edge_tts

TEXT = "안녕하세요, 무지성 대풀롱 동이동순이예요"
VOICE = "ko-KR-SunHiNeural"
OUTPUT_PATH = Path(__file__).resolve().parent / "audio" / "ms-edge.mp3"


async def main() -> None:
    """텍스트를 Microsoft Edge TTS로 변환하여 MP3 파일로 저장한다."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save(str(OUTPUT_PATH))


if __name__ == "__main__":
    asyncio.run(main())
