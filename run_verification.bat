@echo off
echo Running verification...
call conda activate yolov11
if %errorlevel% neq 0 (
    echo Conda activation failed. Trying python directly...
)
python tests/test_tcp_connectivity.py
