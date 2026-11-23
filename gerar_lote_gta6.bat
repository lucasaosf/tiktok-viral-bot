@echo off
title TikTok Viral Bot - Gerador Semana GTA 6
cd /d "%~dp0"
echo ===================================================
echo   TIKTOK VIRAL BOT - GERADOR SEMANA GTA 6
echo   (7 Dias x 3 Posts/Dia = 21 Videos Prontos)
echo ===================================================
echo.
echo Horarios de postagem: 14:00, 17:00 e 21:00
echo Background: Cortes de Gameplay em 1080p do GTA 6
echo Voz: Americana Neural (en-US-ChristopherNeural)
echo Legendas: Dinamicas estilo TikTok / MrBeast
echo ===================================================
echo.
python batch_producer.py --days 7 --offset 1
echo.
echo ===================================================
echo   Concluido! Todos os 21 videos estao na pasta "output\"
echo   Plano de agendamento: output\gta6_schedule_plan.json
echo ===================================================
pause
