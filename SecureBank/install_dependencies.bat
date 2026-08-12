@echo off
echo =========================================
echo Installing SecureBank Dependencies...
echo =========================================
python -m pip install --upgrade pip
pip install -r requirements.txt
echo =========================================
echo Dependencies installed successfully!
echo You can now run the application with:
echo python main.py
echo =========================================
pause
