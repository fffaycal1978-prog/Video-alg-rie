from pathlib import Path
import subprocess
import urllib.request
import random

# Vidéos libres issues de Pexels CDN, utilisées comme base MVP.
VIDEO_LIBRARY = {
    "business": [
        "https://videos.pexels.com/video-files/3209828/3209828-uhd_2560_1440_25fps.mp4",
        "https://videos.pexels.com/video-files/3184300/3184300-uhd_2560_1440_25fps.mp4"
    ],
    "technology": [
        "https://videos.pexels.com/video-files/3129671/3129671-uhd_2560_1440_30fps.mp4",
        "https://videos.pexels.com/video-files/3194277/3194277-uhd_2560_1440_30fps.mp4"
    ],
    "city": [
        "https://videos.pexels.com/video-files/2278095/2278095-uhd_2560_1440_24fps.mp4"
    ],
    "office": [
        "https://videos.pexels.com/video-files/3184465/3184465-uhd_2560_1440_25fps.mp4"
    ],
    "phone": [
        "https://videos.pexels.com/video-files/6774763/6774763-hd_1920_1080_25fps.mp4"
    ],
    "nature": [
        "https://videos.pexels.com/video-files/3571264/3571264-uhd_2560_1440_30fps.mp4"
    ],
}

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def download_file(url: str, dest: Path):
    urllib.request.urlretrieve(url, dest)
    return dest

def create_video(scenes, audio_path: Path, job_dir: Path, ratio: str = "9:16") -> Path:
    clips_dir = job_dir / "clips"
    clips_dir.mkdir(exist_ok=True)

    prepared = []
    width, height = (1080, 1920) if ratio == "9:16" else (1920, 1080)

    for i, scene in enumerate(scenes, start=1):
        urls = VIDEO_LIBRARY.get(scene.get("keyword", "business"), VIDEO_LIBRARY["business"])
        url = random.choice(urls)
        raw = clips_dir / f"raw_{i}.mp4"
        clip = clips_dir / f"clip_{i}.mp4"
        download_file(url, raw)

        # Clip court, format vertical/horizontal, sans audio.
        vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1"
        run([
            "ffmpeg", "-y",
            "-i", str(raw),
            "-t", "5",
            "-vf", vf,
            "-an",
            "-r", "30",
            str(clip)
        ])
        prepared.append(clip)

    concat_file = job_dir / "concat.txt"
    concat_file.write_text("\n".join([f"file '{p.as_posix()}'" for p in prepared]), encoding="utf-8")

    merged = job_dir / "merged.mp4"
    run([
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
        "-c", "copy",
        str(merged)
    ])

    final = job_dir / "final.mp4"
    run([
        "ffmpeg", "-y",
        "-i", str(merged),
        "-i", str(audio_path),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "-pix_fmt", "yuv420p",
        str(final)
    ])
    return final
