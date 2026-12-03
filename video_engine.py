import os
import json
import subprocess
import random
from typing import List, Optional, Tuple

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CLIPS_DIR = os.path.join(ASSETS_DIR, "gta6_clips")
TEMP_DIR = os.path.join(BASE_DIR, "temp")
USED_CUTS_FILE = os.path.join(TEMP_DIR, "used_cuts.json")


def _probe_duration(video_path: str) -> float:
    probe_cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", video_path
    ]
    res = subprocess.run(probe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    return float(res.stdout.strip())


def _discover_gta_sources(primary_bg: str) -> List[str]:
    """Coleta todos os vídeos de GTA disponíveis em assets/ e assets/gta6_clips/ (ignorando roblox_bg.mp4)."""
    sources = []
    if primary_bg and os.path.exists(primary_bg):
        sources.append(os.path.abspath(primary_bg))

    if os.path.exists(ASSETS_DIR):
        for fname in sorted(os.listdir(ASSETS_DIR)):
            if fname.lower().endswith((".mp4", ".mkv", ".mov")) and "roblox" not in fname.lower():
                full = os.path.abspath(os.path.join(ASSETS_DIR, fname))
                if full not in sources:
                    sources.append(full)

    if os.path.exists(CLIPS_DIR):
        for fname in sorted(os.listdir(CLIPS_DIR)):
            if fname.lower().endswith((".mp4", ".mkv", ".mov")):
                full = os.path.abspath(os.path.join(CLIPS_DIR, fname))
                if full not in sources:
                    sources.append(full)

    return sources


def _pick_non_repeating_cuts(sources: List[str], total_duration: float, cut_len: float = 4.0) -> List[Tuple[str, float, float]]:
    """
    Divide todas as gameplays disponíveis em janelas de `cut_len` segundos
    e escolhe cortes sem repetir cenas no mesmo vídeo nem entre vídeos consecutivos.
    """
    all_windows: List[Tuple[str, float, float]] = []
    for src in sources:
        try:
            dur = _probe_duration(src)
        except Exception:
            continue
        t = 0.0
        while t + 2.5 <= dur:
            seg_d = min(cut_len, dur - t)
            all_windows.append((src, round(t, 2), round(seg_d, 2)))
            t += cut_len

    if not all_windows:
        return [(sources[0], 0.0, total_duration)]

    os.makedirs(TEMP_DIR, exist_ok=True)
    used_keys = set()
    if os.path.exists(USED_CUTS_FILE):
        try:
            with open(USED_CUTS_FILE, "r", encoding="utf-8") as f:
                used_keys = set(json.load(f))
        except Exception:
            used_keys = set()

    def key_of(w: Tuple[str, float, float]) -> str:
        return f"{os.path.basename(w[0])}@{w[1]}"

    available = [w for w in all_windows if key_of(w) not in used_keys]
    random.shuffle(available)

    chosen: List[Tuple[str, float, float]] = []
    covered = 0.0

    while covered < total_duration:
        if not available:
            # Todas as janelas já foram usadas: reinicia o ciclo mantendo embaralhamento
            used_keys.clear()
            already_in_video = {key_of(c) for c in chosen}
            available = [w for w in all_windows if key_of(w) not in already_in_video]
            if not available:
                available = list(all_windows)
            random.shuffle(available)

        pick = available.pop(0)
        chosen.append(pick)
        used_keys.add(key_of(pick))
        covered += pick[2]

    with open(USED_CUTS_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(used_keys), f, indent=2)

    return chosen


def render_viral_video(
    background_video_path: str,
    voiceover_audio_path: str,
    subtitle_ass_path: str,
    output_video_path: str,
    start_offset: Optional[float] = None
) -> str:
    """
    Renderiza vídeo vertical 9:16 (1080x1920) com múltiplos cortes dinâmicos
    de gameplay sem repetir cenas, legendas ASS queimadas e narração neural.
    """
    if not os.path.exists(background_video_path):
        raise FileNotFoundError(f"Background video not found: {background_video_path}")
    if not os.path.exists(voiceover_audio_path):
        raise FileNotFoundError(f"Voiceover audio not found: {voiceover_audio_path}")
    if not os.path.exists(subtitle_ass_path):
        raise FileNotFoundError(f"Subtitle file not found: {subtitle_ass_path}")

    audio_duration = _probe_duration(voiceover_audio_path)
    total_duration = audio_duration + 0.5

    os.makedirs(os.path.dirname(os.path.abspath(output_video_path)), exist_ok=True)
    clean_sub_path = os.path.abspath(subtitle_ass_path).replace("\\", "/").replace(":", "\\:").replace("'", "'\\''")

    sources = _discover_gta_sources(background_video_path)
    cuts = _pick_non_repeating_cuts(sources, total_duration, cut_len=4.0)

    cmd = ["ffmpeg", "-y"]
    filter_parts = []
    concat_inputs = []

    for idx, (src, st, seg_d) in enumerate(cuts):
        cmd.extend(["-ss", str(st), "-t", str(seg_d), "-i", src])
        filter_parts.append(
            f"[{idx}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v{idx}]"
        )
        concat_inputs.append(f"[v{idx}]")

    audio_idx = len(cuts)
    cmd.extend(["-i", voiceover_audio_path])

    filter_parts.append(
        f"{''.join(concat_inputs)}concat=n={len(cuts)}:v=1:a=0[vcat];"
        f"[vcat]subtitles='{clean_sub_path}'[vout]"
    )

    cmd.extend([
        "-filter_complex", ";".join(filter_parts),
        "-map", "[vout]",
        "-map", f"{audio_idx}:a:0",
        "-t", str(round(total_duration, 2)),
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "24",
        "-maxrate", "4500k",
        "-bufsize", "8000k",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        output_video_path
    ])

    print(f"🎬 [Video Engine] Renderizando {total_duration:.1f}s com {len(cuts)} cortes únicos de {len(sources)} fonte(s)...")
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        print("FFmpeg stderr:", result.stderr[-800:])
        raise RuntimeError(f"FFmpeg render failed with exit code {result.returncode}")

    print(f"✅ [Video Engine] Vídeo renderizado com sucesso: {output_video_path}")
    return output_video_path
