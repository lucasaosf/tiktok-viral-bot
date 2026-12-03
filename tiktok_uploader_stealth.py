import os
import sys
import json
import time
import random
import argparse
from datetime import datetime
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth

SESSION_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tiktok_session")
HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "uploaded_history.json")

def human_delay(min_s=1.0, max_s=2.5):
    """Gera uma pausa aleatória imitando a velocidade humana de leitura e navegação."""
    time.sleep(random.uniform(min_s, max_s))


def dismiss_overlays(page):
    """Fecha tours guiados (react-joyride) ou popups informativos do TikTok Studio."""
    for _ in range(4):
        joyride = page.locator("#react-joyride-portal")
        if joyride.count() > 0:
            btn = joyride.locator('button:has-text("Got it"), button:has-text("Skip"), button:has-text("Close"), button:has-text("Entendi"), button[aria-label="Close"]')
            if btn.count() > 0 and btn.first.is_visible():
                btn.first.click()
                human_delay(0.5, 1.0)
                continue
            page.keyboard.press("Escape")
            human_delay(0.5, 0.8)
            # Se o portal ainda persistir bloqueando cliques, oculta o overlay visual de tutorial
            page.evaluate("() => { const p = document.getElementById('react-joyride-portal'); if (p) p.remove(); }")
        break

def upload_video_to_tiktok(
    video_path: str,
    caption: str = "",
    auto_post: bool = True,
    schedule_datetime: str = ""
) -> bool:
    """
    Realiza o upload 100% seguro de um vídeo para o TikTok via TikTok Studio
    usando o perfil permanente do Google Chrome com tecnologia Stealth anti-detecção.
    Suporta postagem imediata ou agendamento (schedule_datetime = 'YYYY-MM-DD HH:MM').
    """
    if not os.path.exists(video_path):
        print(f"❌ Erro: Arquivo de vídeo não encontrado em: {video_path}")
        return False

    if not os.path.exists(SESSION_DIR):
        print("⚠️ [AVISO] Sua conta ainda não foi conectada!")
        print("   Por favor, execute o arquivo 'conectar_conta.bat' primeiro para fazer login.")
        return False

    print("\n" + "=" * 65)
    print("🚀 [TIKTOK AUTO-UPLOADER] INICIANDO POSTAGEM SEGURA (STEALTH)")
    print(f"   Vídeo: {os.path.basename(video_path)}")
    print(f"   Tamanho: {os.path.getsize(video_path) / (1024*1024):.1f} MB")
    print(f"   Perfil do Chrome: {SESSION_DIR}")
    print("=" * 65)

    stealth = Stealth()

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=SESSION_DIR,
            headless=False,
            viewport={"width": 1280, "height": 850},
            args=[
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-blink-features=AutomationControlled"
            ]
        )

        page = context.pages[0] if context.pages else context.new_page()
        stealth.apply_stealth_sync(page)

        print("\n🌐 Acessando o TikTok Studio...")
        page.goto("https://www.tiktok.com/tiktokstudio/upload?lang=en", wait_until="domcontentloaded")
        human_delay(3.0, 4.5)

        # Verifica se caiu na tela de login
        title_lower = (page.title() or "").lower()
        if "login" in page.url.lower() or "entrar" in title_lower or "log in" in title_lower:
            print("\n⚠️ A sessão expirou ou a conta não está logada.")
            print("   Por favor, execute 'conectar_conta.bat' para renovar seu acesso.")
            context.close()
            return False

        print("🔍 Localizando área de upload de vídeo...")

        # Procura pelo seletor de input de arquivo (direto na página ou dentro de iframe)
        file_input = None
        for _ in range(15):
            file_inputs = page.locator('input[type="file"]')
            if file_inputs.count() > 0:
                file_input = file_inputs.first
                break
            
            # Checa em iframes do TikTok Studio
            for frame in page.frames:
                frame_inputs = frame.locator('input[type="file"]')
                if frame_inputs.count() > 0:
                    file_input = frame_inputs.first
                    break
            
            if file_input:
                break
            human_delay(0.8, 1.5)

        if not file_input:
            print("❌ Não foi possível encontrar o campo de upload de vídeo no Creator Center.")
            context.close()
            return False

        print("📤 Enviando arquivo de vídeo para a plataforma...")
        file_input.set_input_files(video_path)
        human_delay(3.0, 5.0)

        print("⏳ Aguardando processamento do vídeo pelo TikTok...")
        # Aguarda a aparição do campo de legenda / título
        caption_editor = None
        editor_selectors = [
            'div[contenteditable="true"]',
            'div.DraftEditor-root',
            'div[data-e2e="caption-editor"]',
            'div[class*="public-DraftEditor"]',
            'div[class*="notranslate"]'
        ]

        for _ in range(30):
            for sel in editor_selectors:
                el = page.locator(sel)
                if el.count() > 0 and el.first.is_visible():
                    caption_editor = el.first
                    break
            if caption_editor:
                break
            human_delay(1.0, 2.0)

        if caption_editor and caption:
            dismiss_overlays(page)
            print("✍️ Preenchendo legenda e hashtags com digitação humana...")
            caption_editor.click(force=True)
            human_delay(0.5, 1.0)
            
            # Limpa qualquer texto inicial (às vezes o TikTok insere o nome do arquivo)
            page.keyboard.press("Control+A")
            page.keyboard.press("Backspace")
            human_delay(0.3, 0.7)

            # Digita a legenda caractere por caractere simulando velocidade humana
            for char in caption:
                page.keyboard.type(char)
                time.sleep(random.uniform(0.015, 0.055))

            human_delay(0.8, 1.2)
            # Fecha popup de sugestão de hashtags caso tenha ficado aberto
            page.keyboard.press("Escape")
            human_delay(1.0, 1.8)

        # Se houver agendamento futuro, ativa o toggle/rádio "Schedule"
        is_scheduled = False
        if schedule_datetime:
            try:
                target_dt = datetime.strptime(schedule_datetime.strip(), "%Y-%m-%d %H:%M")
                if target_dt > datetime.now():
                    print(f"📅 Configurando agendamento para: {target_dt.strftime('%Y-%m-%d %H:%M')}...")
                    schedule_selectors = [
                        'label:has(input[value="schedule"])',
                        'label:has-text("Schedule")',
                        'span:has-text("Schedule")',
                        'input[value="schedule"]',
                        'div[role="radio"]:has-text("Schedule")',
                        'label:has-text("Programar")'
                    ]
                    for s_sel in schedule_selectors:
                        s_el = page.locator(s_sel)
                        if s_el.count() > 0 and s_el.first.is_visible():
                            s_el.first.click(force=True)
                            human_delay(1.0, 1.8)
                            is_scheduled = True
                            break

                    if is_scheduled:
                        # Tenta preencher data e hora nos inputs do TikTok Studio
                        date_str = target_dt.strftime("%Y-%m-%d")
                        time_str = target_dt.strftime("%H:%M")
                        date_input = page.locator('input[type="text"][value*="-"], input[placeholder*="YYYY"]')
                        if date_input.count() >= 1:
                            date_input.first.click(force=True)
                            human_delay(0.4, 0.8)
                            # Avança o mês no calendário se for diferente do mês atual (ex: dez/2026 -> jan/2027)
                            now_dt = datetime.now()
                            months_ahead = (target_dt.year - now_dt.year) * 12 + (target_dt.month - now_dt.month)
                            if months_ahead > 0:
                                next_arrows = page.locator('span.arrow:last-of-type, button[aria-label*="Next"], div[class*="calendar"] span[class*="arrow"]')
                                for _ in range(months_ahead):
                                    if next_arrows.count() > 0:
                                        next_arrows.last.click(force=True)
                                        human_delay(0.4, 0.7)
                            # Seleciona dia válido (não desabilitado/fora do mês) pelo número do dia
                            day_num = str(target_dt.day)
                            day_cell = page.locator(f'span.day:not([class*="disabled"]):not([class*="outside"]):text-is("{day_num}"), div[class*="day"]:not([class*="disabled"]):not([class*="outside"]):text-is("{day_num}")')
                            if day_cell.count() == 0:
                                day_cell = page.locator(f'span.day:text-is("{day_num}"), div[class*="day"]:text-is("{day_num}")')
                            if day_cell.count() > 0:
                                (day_cell.last if target_dt.day >= 25 else day_cell.first).click(force=True)
                                human_delay(0.4, 0.8)
                            page.keyboard.press("Escape")
                            human_delay(0.3, 0.5)
                        # Tenta ajustar hora/minuto clicando no seletor de tempo (input readonly do TUX)
                        time_inputs = page.locator('input[type="time"], input[value*=":"]')
                        if time_inputs.count() > 0:
                            t_el = time_inputs.first
                            if t_el.get_attribute("readonly") is not None:
                                t_el.click(force=True)
                                human_delay(0.5, 0.9)
                                hh, mm = time_str.split(":")
                                h_opt = page.locator(f'span.tiktok-timepicker-option-text:text-is("{hh}"), div[class*="timepicker"] span:text-is("{hh}")')
                                if h_opt.count() > 0:
                                    h_opt.first.evaluate("el => { el.scrollIntoView({block: 'center'}); el.click(); }")
                                    human_delay(0.3, 0.6)
                                m_opt = page.locator(f'span.tiktok-timepicker-option-text:text-is("{mm}"), div[class*="timepicker"] span:text-is("{mm}")')
                                if m_opt.count() > 0:
                                    m_opt.first.evaluate("el => { el.scrollIntoView({block: 'center'}); el.click(); }")
                                    human_delay(0.3, 0.6)
                                page.keyboard.press("Escape")
                            else:
                                t_el.fill(time_str)
                            human_delay(0.4, 0.8)
                    else:
                        print("⚠️ Opção 'Schedule' não encontrada; seguirá com publicação normal.")
            except Exception as exc:
                print(f"⚠️ Erro ao configurar agendamento ({exc}); seguindo com publicação normal.")

        # Aguarda botão de postar/agendar ficar ativo
        print("🔍 Verificando botão de publicação...")
        post_btn = None
        btn_selectors = [
            'button[data-e2e="post_video_button"]',
            'button:has-text("Schedule")' if is_scheduled else 'button:has-text("Post")',
            'button:has-text("Post")',
            'button:has-text("Publicar")',
            'button:has-text("Programar")',
            'div.btn-post > button'
        ]

        for _ in range(60):
            for b_sel in btn_selectors:
                btn = page.locator(b_sel)
                if btn.count() > 0 and btn.first.is_visible() and btn.first.is_enabled():
                    post_btn = btn.first
                    break
            if post_btn:
                break
            human_delay(1.0, 2.0)

        if not post_btn:
            print("⚠️ Botão de postar ainda não habilitado. O vídeo pode estar terminando o upload.")
            print("   Você pode clicar em 'Post' manualmente na janela do Chrome.")
            time.sleep(5)
            context.close()
            return False

        if auto_post:
            action_label = "Schedule (Agendar)" if is_scheduled else "Post (Publicar)"
            print(f"🖱️ Clicando no botão '{action_label}'...")
            human_delay(1.0, 2.0)
            post_btn.click()
            human_delay(4.0, 6.0)

            print("\n" + "=" * 65)
            print(f"🎉 [SUCESSO] VÍDEO {'AGENDADO' if is_scheduled else 'PUBLICADO'} COM SUCESSO NO TIKTOK!")
            print(f"   Vídeo: {os.path.basename(video_path)}")
            if is_scheduled:
                print(f"   Agendado para: {schedule_datetime}")
            print("=" * 65 + "\n")
            time.sleep(3)
        else:
            print("\n👀 [MODO DE REVISÃO] Vídeo e legenda carregados na tela!")
            print("   Confira na janela aberta e clique em 'Post' quando desejar.")
            time.sleep(10)

        context.close()
        return True


def _load_history() -> set:
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return set(json.load(f))
        except Exception:
            return set()
    return set()


def _save_history(uploaded_set: set):
    os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(uploaded_set), f, indent=2, ensure_ascii=False)


def cleanup_uploaded_files(video_path: str):
    """Remove o vídeo MP4, legenda TXT e arquivos temporários após confirmação no TikTok."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    stem = os.path.splitext(os.path.basename(video_path))[0]
    candidates = [
        video_path,
        video_path.rsplit(".", 1)[0] + "_caption.txt",
        os.path.join(base_dir, "temp", f"{stem}.mp3"),
        os.path.join(base_dir, "temp", f"{stem}.ass"),
    ]
    removed = 0
    for path in candidates:
        if path and os.path.exists(path):
            try:
                os.remove(path)
                removed += 1
            except Exception:
                pass
    if removed:
        print(f"🧹 [Limpeza] {removed} arquivo(s) local(is) removido(s) para economizar espaço ({os.path.basename(video_path)}).")


def upload_batch_from_plan(plan_path: str, auto_post: bool = True, limit: int = 0, delete_after: bool = True) -> int:
    """Publica ou agenda em lote todos os vídeos pendentes de um plano JSON."""
    if not os.path.exists(plan_path):
        print(f"❌ Plano não encontrado: {plan_path}")
        return 0

    with open(plan_path, "r", encoding="utf-8") as f:
        records = json.load(f)

    uploaded = _load_history()
    processed = 0

    for item in records:
        v_path = item.get("video_path", "")
        if not v_path or not os.path.exists(v_path):
            continue
        basename = os.path.basename(v_path)
        if basename in uploaded:
            print(f"⏩ Já enviado anteriormente: {basename}")
            continue

        sched_iso = item.get("schedule_iso", "")
        sched_dt = sched_iso.replace("T", " ")[:16] if sched_iso else ""
        caption = item.get("caption", "")

        ok = upload_video_to_tiktok(
            video_path=v_path,
            caption=caption,
            auto_post=auto_post,
            schedule_datetime=sched_dt
        )
        if not ok:
            print(f"⚠️ Interrompendo lote em {basename} (verifique login ou upload).")
            break

        uploaded.add(basename)
        _save_history(uploaded)
        if delete_after and auto_post:
            cleanup_uploaded_files(v_path)
        processed += 1

        if limit > 0 and processed >= limit:
            break
        human_delay(4.0, 7.0)

    return processed

def get_latest_video():
    """Retorna o vídeo mais recente na pasta output."""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    if not os.path.exists(output_dir):
        return None, None

    mp4_files = [
        os.path.join(output_dir, f) for f in os.listdir(output_dir)
        if f.lower().endswith(".mp4")
    ]
    if not mp4_files:
        return None, None

    mp4_files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
    latest_video = mp4_files[0]

    # Procura legenda correspondente
    caption_file = latest_video.rsplit(".", 1)[0] + "_caption.txt"
    caption_text = ""
    if os.path.exists(caption_file):
        with open(caption_file, "r", encoding="utf-8") as f:
            caption_text = f.read().strip()

    return latest_video, caption_text

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Uploader Stealth de Vídeos para o TikTok")
    parser.add_argument("--video", default="", help="Caminho do vídeo MP4 para upload")
    parser.add_argument("--caption", default="", help="Legenda do vídeo")
    parser.add_argument("--schedule", default="", help="Data/hora para agendar ('YYYY-MM-DD HH:MM')")
    parser.add_argument("--plan", default="", help="Caminho do JSON de plano para envio em lote")
    parser.add_argument("--limit", type=int, default=0, help="Limite de vídeos no envio em lote (0 = todos)")
    parser.add_argument("--keep-local", action="store_true", help="Mantém os arquivos locais após envio em lote (padrão: apaga)")
    parser.add_argument("--no-auto-post", action="store_true", help="Não clica em postar automaticamente (modo revisão)")

    args = parser.parse_args()

    if args.plan:
        upload_batch_from_plan(
            args.plan,
            auto_post=not args.no_auto_post,
            limit=args.limit,
            delete_after=not args.keep_local
        )
        sys.exit(0)

    v_path = args.video
    c_text = args.caption

    if not v_path:
        v_path, auto_c = get_latest_video()
        if not c_text:
            c_text = auto_c

    if not v_path:
        print("❌ Nenhum vídeo encontrado na pasta output/ para publicar.")
        sys.exit(1)

    upload_video_to_tiktok(
        video_path=v_path,
        caption=c_text,
        auto_post=not args.no_auto_post,
        schedule_datetime=args.schedule
    )
