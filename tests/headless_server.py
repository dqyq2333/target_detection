import sys
import os

# Add parent directory to sys.path to import server modules
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.insert(0, parent_dir)

try:
    from server import mainwindow
    from PySide6.QtWidgets import QApplication
    from PySide6.QtCore import QTimer, QCoreApplication
except ImportError as e:
    print(f"Import Error: {e}")
    sys.exit(1)

def run_headless_server():
    # Initialize QApplication
    # For headless, we might need platform args, but let's try standard first
    app = QApplication(sys.argv)
    
    # Create main window
    window = mainwindow()
    
    # Start listening automatically (simulating button click)
    print("Starting server listen...")
    window.listen_client()
    
    if window.server.isListening():
        print(f"Server is listening on port {window.server.serverPort()}")
    else:
        print("Failed to start listening!")
        sys.exit(1)
        
    # Auto-shutdown after 15 seconds to prevent hanging
    QTimer.singleShot(15000, app.quit)
    
    # Start event loop
    print(" entering event loop...")
    sys.exit(app.exec())

if __name__ == "__main__":
    run_headless_server()
