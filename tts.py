from pathlib import Path
import edge_tts

VOICE_BY_LANG = {
    "fr": "fr-FR-HenriNeural",
    "en": "en-US-GuyNeural",
    "ar": "ar-DZ-IsmaelNeural",
}

async def create_voiceover(text: str, job_dir: Path, language: str = "fr") -> Path:
    voice = VOICE_BY_LANG.get(language, "fr-FR-HenriNeural")
    audio_path = job_dir / "voice.mp3"
    communicate = edge_tts.Communicate(text=text, voice=voice)
    await communicate.save(str(audio_path))
    return audio_path
