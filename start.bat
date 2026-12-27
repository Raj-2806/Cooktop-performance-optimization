@echo off
cd /d "%~dp0"
py -m pip install -r requirements.txt
py main.py
if exist chart.png start "" chart.png
pause
