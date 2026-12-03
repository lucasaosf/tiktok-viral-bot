import os
import sys
import time
import json
import argparse
from datetime import datetime, timedelta

from story_generator import get_gta6_stories, ensure_cta
from voice_engine import generate_voice
from subtitle_engine import generate_ass_subtitles
from video_engine import render_viral_video

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
TEMP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp")

GTA6_VIDEO = os.path.join(ASSETS_DIR, "gta6_bg.mp4")
ROBLOX_VIDEO = os.path.join(ASSETS_DIR, "roblox_bg.mp4")
BACKGROUND_VIDEO = GTA6_VIDEO if os.path.exists(GTA6_VIDEO) else ROBLOX_VIDEO

DEFAULT_HASHTAGS = "#gta6 #grandtheftauto6 #gta #rockstargames #gta6trailer #gaming #fyp #foryou #viral #trending #ps5 #xbox #vicecity"

SLOT_HOURS = ["14:00", "17:00", "21:00"]

def produce_batch(start_day_offset: int = 1, total_days: int = 7, story_start_index: int = 0):
    """
    Produz em lote os vídeos para a semana toda (3 por dia = 21 vídeos de GTA 6),
    gerando nomes organizados por Dia e Horário de agendamento:
    Ex: D01_14h_gta6_map_scale.mp4
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    base_date = datetime.now()
    schedule_records = []

    print("\n" + "=" * 65)
    print("🏭 [BATCH PRODUCER] INICIANDO PRODUÇÃO EM MASSA - GTA 6 VIRAL")
    print(f"   Dias a cobrir: {total_days} dias (3 vídeos por dia = {total_days * 3} vídeos)")
    print(f"   Background: {os.path.basename(BACKGROUND_VIDEO)}")
    print(f"   Horários por dia: {', '.join(SLOT_HOURS)} (Horário Nobre)")
    print("=" * 65 + "\n")

    current_story_idx = story_start_index
    total_produced = 0

    gta6_stories = get_gta6_stories()
    for d in range(total_days):
        target_day = base_date + timedelta(days=(start_day_offset + d))
        date_str = target_day.strftime("%Y-%m-%d")
        day_num = start_day_offset + d  # Ex: D01, D02...

        for slot_idx, slot_time in enumerate(SLOT_HOURS):
            hour_str = slot_time.split(":")[0] + "h"
            story = gta6_stories[current_story_idx % len(gta6_stories)]
            story_id = story.get("id", f"story_{current_story_idx}")

            prefix = f"D{day_num:02d}_{hour_str}_{story_id}"
            audio_path = os.path.join(TEMP_DIR, f"{prefix}.mp3")
            subs_path = os.path.join(TEMP_DIR, f"{prefix}.ass")
            video_path = os.path.join(OUTPUT_DIR, f"{prefix}.mp4")
            caption_path = os.path.join(OUTPUT_DIR, f"{prefix}_caption.txt")

            # Se o vídeo já foi renderizado anteriormente, pula
            if os.path.exists(video_path) and os.path.getsize(video_path) > 5 * 1024 * 1024:
                print(f"⏩ [Vídeo já existe] {prefix}.mp4 (pulando renderização)")
            else:
                print("\n" + "-" * 60)
                print(f"🎬 Renderizando [{total_produced + 1}/{total_days * 3}]: Dia {day_num:02d} ({date_str} às {slot_time})")
                print(f"   Título: {story['title']}")
                print(f"   Hook: \"{story['hook']}\"")
                print("-" * 60)

                # 1. Narração neural de alta retenção (com CTA completo: seguir, curtir, compartilhar e comentar)
                duration, cues = generate_voice(ensure_cta(story["text"]), audio_path, voice="en-US-ChristopherNeural")
                # 2. Legendas dinâmicas estilizadas (formato TikTok)
                generate_ass_subtitles(cues, subs_path)
                # 3. Renderização FFmpeg com gameplay de GTA 6 em loop
                render_viral_video(BACKGROUND_VIDEO, audio_path, subs_path, video_path)

            caption = (
                f"{story['hook']}\n\n"
                f"{story['title']} 🎮 Vice City 2025/2026\n\n"
                f"Are you hyped for GTA 6? Drop a comment below! 👇\n\n"
                f"{DEFAULT_HASHTAGS}"
            )
            with open(caption_path, "w", encoding="utf-8") as f:
                f.write(caption)

            schedule_records.append({
                "day_number": day_num,
                "scheduled_date": date_str,
                "scheduled_time": slot_time,
                "schedule_iso": f"{date_str}T{slot_time}:00",
                "video_path": video_path,
                "caption_path": caption_path,
                "title": story["title"],
                "hook": story["hook"],
                "caption": caption
            })

            current_story_idx += 1
            total_produced += 1

    # Salva o plano completo de agendamento em JSON (novo e legado)
    plan_path = os.path.join(OUTPUT_DIR, "gta6_schedule_plan.json")
    legacy_plan_path = os.path.join(OUTPUT_DIR, "lote_1_schedule_plan.json")
    with open(plan_path, "w", encoding="utf-8") as f:
        json.dump(schedule_records, f, indent=2, ensure_ascii=False)
    with open(legacy_plan_path, "w", encoding="utf-8") as f:
        json.dump(schedule_records, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 65)
    print("🎉 [PRODUÇÃO CONCLUÍDA COM SUCESSO]")
    print(f"   Total de vídeos no plano: {len(schedule_records)}")
    print(f"   Plano de agendamento salvo em: {plan_path}")
    print("=" * 65 + "\n")

    return schedule_records

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Produtor em lote GTA 6 (TikTok US / Global)")
    parser.add_argument("--days", type=int, default=7, help="Quantidade de dias a produzir (3 vídeos/dia, padrão: 7)")
    parser.add_argument("--offset", type=int, default=1, help="Dia inicial (1 = amanhã)")
    parser.add_argument("--start-idx", type=int, default=0, help="Índice inicial da história (padrão: 0)")
    args = parser.parse_args()

    produce_batch(start_day_offset=args.offset, total_days=args.days, story_start_index=args.start_idx)
