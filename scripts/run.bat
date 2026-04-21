@echo off
REM desktop-pests Windows 실행 래퍼
REM 사용: run.bat [옵션]
REM   run.bat                        → 도라에몽 3마리
REM   run.bat --pet cockroach --count 5
REM   run.bat --list                  → 사용 가능한 펫 목록

cd /d "%~dp0.."
python -m src.main %*
