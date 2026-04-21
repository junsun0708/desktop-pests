@echo off
REM Windows 용 단일 .exe 빌드 스크립트
REM 요구사항: Python 3.10+, 가상환경 권장
REM
REM 이 파일을 더블클릭하거나 cmd 에서 실행하면
REM   dist\desktop-pests.exe
REM 파일 하나가 생성된다. 이 파일만 다른 PC 로 복사해 더블클릭하면 바로 실행.

setlocal
cd /d "%~dp0.."

echo ==============================================
echo  desktop-pests Windows 빌드 시작
echo ==============================================

REM 가상환경 있으면 사용, 없으면 시스템 Python 사용.
if exist ".venv\Scripts\python.exe" (
    set "PY=.venv\Scripts\python.exe"
    echo [venv] .venv 감지됨
) else (
    set "PY=python"
    echo [venv] .venv 미감지 — 시스템 python 사용
)

echo.
echo [1/3] pyinstaller 설치 여부 확인
%PY% -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo       미설치 — pip install pyinstaller
    %PY% -m pip install --upgrade pip
    %PY% -m pip install pyinstaller
    if errorlevel 1 (
        echo [ERROR] pyinstaller 설치 실패
        exit /b 1
    )
)

echo.
echo [2/3] 이전 빌드 산출물 정리
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist desktop-pests.spec del /q desktop-pests.spec

echo.
echo [3/3] PyInstaller 빌드 (--onefile --noconsole)
%PY% -m PyInstaller ^
    --onefile ^
    --noconsole ^
    --name desktop-pests ^
    --paths . ^
    --collect-submodules src ^
    run_app.py

if errorlevel 1 (
    echo [ERROR] 빌드 실패
    exit /b 1
)

echo.
echo ==============================================
echo  빌드 완료: dist\desktop-pests.exe
echo  이 파일만 다른 PC 로 복사해 더블클릭하면 실행됩니다.
echo ==============================================

endlocal
