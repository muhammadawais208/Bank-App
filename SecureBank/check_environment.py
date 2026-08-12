import sys
import os

def check_python_version():
    print("Checking Python version...")
    if sys.version_info < (3, 8):
        print("ERROR: Python 3.8 or higher is required.")
        return False
    print(f"[OK] Python version {sys.version.split()[0]}")
    return True

def check_packages():
    print("Checking required packages...")
    missing_packages = []
    
    try:
        from argon2 import PasswordHasher
    except ImportError:
        print("ERROR: 'argon2-cffi' is not installed.")
        missing_packages.append("argon2-cffi")
        
    try:
        import customtkinter
    except ImportError:
        print("ERROR: 'customtkinter' is not installed.")
        missing_packages.append("customtkinter")
        
    try:
        import mysql.connector
    except ImportError:
        print("ERROR: 'mysql-connector-python' is not installed.")
        missing_packages.append("mysql-connector-python")
        
    try:
        import dotenv
    except ImportError:
        print("ERROR: 'python-dotenv' is not installed.")
        missing_packages.append("python-dotenv")
        
    try:
        import PIL
    except ImportError:
        print("ERROR: 'Pillow' is not installed.")
        missing_packages.append("Pillow")

    if missing_packages:
        print("\nMissing packages detected! Please run the following command:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    print("[OK] All required packages are installed.")
    return True

def check_env_vars():
    print("Checking environment variables...")
    # Safe import since we already checked for dotenv
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        return False
    
    required_vars = ["DB_HOST", "DB_PORT", "DB_USER", "DB_NAME"]
    missing = [var for var in required_vars if not os.getenv(var)]
    
    if missing:
        print(f"WARNING: Missing environment variables in .env: {', '.join(missing)}")
        return False
    print("[OK] .env variables found.")
    return True

def check_database_connectivity():
    print("Checking database connectivity...")
    try:
        import mysql.connector
        from dotenv import load_dotenv
        load_dotenv()
        
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "secure_bank")
        )
        if conn.is_connected():
            print("[OK] Database connection successful.")
            conn.close()
            return True
    except Exception as e:
        print(f"ERROR: Database connection failed. {str(e)}")
        print("Please ensure XAMPP MySQL is running and the 'secure_bank' database exists.")
        return False

def run_diagnostics():
    print("="*50)
    print("SecureBank Environment Diagnostics")
    print("="*50)
    
    v_ok = check_python_version()
    p_ok = check_packages()
    
    if not p_ok:
        print("\nDiagnostics failed due to missing packages.")
        print("Run 'install_dependencies.bat' or 'pip install -r requirements.txt'")
        return False
        
    e_ok = check_env_vars()
    db_ok = check_database_connectivity()
    
    print("="*50)
    if v_ok and p_ok and db_ok:
        print("Diagnostics completed successfully. Ready to launch.")
        return True
    else:
        print("Diagnostics found issues. Application may fail to run properly.")
        return False

if __name__ == "__main__":
    run_diagnostics()
