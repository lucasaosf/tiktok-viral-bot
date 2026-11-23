# 🎬 TikTok Viral Automation — US & Global (GTA 6 Gameplay Cuts & Dark Channel)

Sistema profissional em Python para criação em massa de **vídeos virais (Shorts/TikTok)** baseados em **cortes de gameplay em alta definição do GTA 6**, **publicação automatizada com tecnologia anti-detecção (Stealth)** e **transmissão contínua de Lives 24/7** com foco em engajamento viral e monetização em **Dólar (USD)** nos **Estados Unidos e internacionalmente**.

---

## 🚀 Como Funciona o Sistema

O robô automatiza o ciclo completo de crescimento no TikTok com conteúdo de GTA 6 em alta:

1. **Roteiros Virais de GTA 6 (`story_generator.py`):**
   - 21 roteiros cobrindo física dos fluidos, tamanho do mapa de Vice City/Leonida, IA da polícia tática, 70%+ de interiores acessíveis, NPCs inteligentes e vazamentos oficiais.
   - Ganchos magnéticos (*hooks*) nos primeiros 3 segundos para máxima retenção de visualização.

2. **Voz Neural Americana (`voice_engine.py`):**
   - Narração natural e cinematográfica usando a voz oficial do TikTok gringo (`en-US-ChristopherNeural` da Microsoft Edge-TTS).
   - Milissegundos exatos mapeados para sincronização e legendagem dinâmica.

3. **Legendas Dinâmicas Coloridas (`subtitle_engine.py`):**
   - Legendas no padrão *pop-up* (amarelo neon e branco com contorno preto) no formato `.ass`.
   - Posicionamento no terço superior para não conflitar com a interface do TikTok.

4. **Renderização Vertical 9:16 com GTA 6 (`video_engine.py`):**
   - Compila gameplay de GTA 6 em loop sem cortes em **1080x1920 a 60 FPS**.

5. **Conexão Segura & Postagem Automática (`tiktok_auth.py` e `tiktok_uploader_stealth.py`):**
   - Usa o executável oficial do Google Chrome com perfil persistente (`tiktok_session/`).
   - Tecnologia **Playwright Stealth** que mascara `navigator.webdriver = false`.
   - Digitação e navegação com variações de velocidade humana para **risco zero** de detecção ou shadowban.

6. **Gerador em Lote da Semana (`batch_producer.py` / `gerar_lote_gta6.bat`):**
   - Gera os 21 vídeos da semana (3 por dia: 14:00, 17:00, 21:00) organizados com plano de agendamento em JSON (`output/gta6_schedule_plan.json`).

---

## 📦 Instalação Rápida

```bash
pip install -r requirements.txt
playwright install chromium
```

---

## 🎯 Como Usar no Dia a Dia (Arquivos .BAT com 1 Clique)

### 1. Conectar a sua Conta (Passo Único):
Dê dois cliques em **`conectar_conta.bat`**.
- O Google Chrome oficial abrirá na página do TikTok.
- Faça login na sua conta (`@lucas.aosf`) via QR Code ou senha.
- Sua sessão ficará salva permanentemente em `tiktok_session/` (o robô nunca mais pedirá senha).

### 2. Gerar Vídeos em Lote:
Dê dois cliques em **`gerar_videos.bat`**.
- Digite a quantidade de vídeos desejada (ex: 3).
- Os vídeos de >60s serão renderizados em `output/` com suas legendas e hashtags.

### 3. Publicar Automaticamente no TikTok:
Dê dois cliques em **`publicar_automatico.bat`**.
- **Opção 1:** O robô abre o Creator Center, faz upload do vídeo mais recente, digita a legenda/hashtags e publica sozinho.
- **Opção 2:** Modo revisão (carrega tudo na tela para você conferir antes de postar).

### 4. Iniciar a Live 24/7:
Dê dois cliques em **`iniciar_live.bat`**.
- **Opção 1:** Inicia a transmissão ao vivo (requer Stream Key no `.env`).
- **Opção 2:** Faz um teste local de 5 segundos.

---

## 🇺🇸 Estratégia de Crescimento (EUA & Europa)
- **Frequência:** 3 vídeos por dia (14:00, 17:00 e 21:00 horário de Brasília — horários nobres nos EUA).
- **Meta:** Atingir 1.000 seguidores para desbloquear a chave de Live RTMP e link na bio.
- **Monetização:** RPM de $0.80 a $2.50+ USD por mil views após qualificação.
