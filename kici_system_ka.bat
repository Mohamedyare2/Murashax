@echo off
title Campaign Management System Launcher
echo ==========================================
echo    Campaign Management System Launcher
echo ==========================================
echo.
echo [1/3] Hubinta Internet-ka...
ping -n 2 8.8.8.8 >nul
if errorlevel 1 (
    echo [DIGNIIN] Internet-ku wuu daciif yahay ama ma jiro. 
    echo System-ku wuxuu u baahan yahay Internet si uu u shaqeeyo.
    echo Haddii aad hubto inaad internet haysato, riix batoon kasta si aad isku daydo...
    pause >nul
)
echo [OK] Internet-ka waa la hubiyey.
echo.
echo [2/3] Kicinaya System-ka...
cd /d "%~dp0campaign_system"
start /b py run.py

echo.
echo [3/3] Furaya Browser-ka...
echo Fadlan sug 5 Ilbidhiqsi... Hadii ay cilad dhacdo kala xidhiidh 0634284015
timeout /t 5 /nobreak >nul
start http://127.0.0.1:5000

echo.
echo ==========================================
echo    SYSTEM-KU WAA DIYAAR!
echo    Haddii browser-ku furmi waayo, fadlan
echo    gali: http://127.0.0.1:5000
echo ==========================================
echo.
echo HA XIDHIN (Window-kan) intaad isticmaalayso system-ka.
pause
