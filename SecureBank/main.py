import sys
import os

# Add current directory to path so absolute imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from check_environment import run_diagnostics

def main():
    # Run environment diagnostics before importing any internal modules
    # that might rely on uninstalled packages
    if not run_diagnostics():
        print("Application startup aborted due to environment issues.")
        sys.exit(1)
        
    # Safe to import now that environment is verified
    from database.connection import Database
    from gui.app import SecureBankApp
    from utils.logger import get_logger

    logger = get_logger("main")
    
    try:
        logger.info("Starting SecureBank Application...")
        
        # Initialize Database connection pool
        Database.initialize_pool()
        
        # Start GUI
        app = SecureBankApp()
        app.mainloop()
        
    except Exception as e:
        logger.critical(f"Application crashed: {str(e)}")
        print("A critical error occurred. Please check the logs.")

if __name__ == "__main__":
    main()
