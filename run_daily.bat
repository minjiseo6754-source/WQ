@echo off
REM 매일 자동 제출 (Windows 작업 스케줄러용). 하루 2개씩, 다 끝나면 자동 no-op.
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
python wq_auto.py --submit >> run.log 2>&1
