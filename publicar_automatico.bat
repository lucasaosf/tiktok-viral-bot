@echo off
title TikTok Bot - Publicar Video Automatico
cd /d "%~dp0"
echo ===================================================
echo   TIKTOK BOT - PUBLICAR VIDEO AUTOMATICO (STEALTH)
echo ===================================================
echo.
echo [1] Publicar o video mais recente automaticamente
echo [2] Abrir modo revisao (preenche o video e legenda para voce conferir)
echo [3] Agendar/Publicar todos os videos pendentes do lote (gta6_schedule_plan.json)
echo ===================================================
set /p opt="Escolha uma opcao (1, 2 ou 3) [padrao: 1]: "

if "%opt%"=="2" (
    python tiktok_uploader_stealth.py --no-auto-post
) else if "%opt%"=="3" (
    python tiktok_uploader_stealth.py --plan output\gta6_schedule_plan.json
) else (
    python tiktok_uploader_stealth.py
)
echo.
pause
