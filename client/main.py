import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

try:
    import qdarktheme
    HAS_THEME = True
except ImportError:
    HAS_THEME = False
    print("Warning: qdarktheme not installed. Running in default theme.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    if HAS_THEME:
        try:
            if hasattr(qdarktheme, 'setup_theme'):
                qdarktheme.setup_theme("auto", additional_qss="""
                    QMainWindow { background-color: #1e1e1e; }
                    QMessageBox { background-color: #2b2b2b; color: white; }
                """)
            elif hasattr(qdarktheme, 'load_stylesheet'):
                app.setStyleSheet(qdarktheme.load_stylesheet())
                
        except Exception as e:
            print(f"Error loading theme: {e}")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())