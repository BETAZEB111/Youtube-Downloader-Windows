@echo off
if exist "%~dp0youtube_gui.py" (
    py "%~dp0youtube_gui.py"
) else if exist "%~dp0youtube_gui.py.txt" (
    py "%~dp0youtube_gui.py.txt"
) else (
    echo [GRESKA] Ne mogu naci fajl youtube_gui.py na Desktopu!
    echo Provjeri da li su .bat fajl i youtube_gui.py na istom mjestu.
)
pause