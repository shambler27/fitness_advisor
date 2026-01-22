from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, 
    QLabel, QMessageBox, QSpacerItem, QSizePolicy
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

from utils import Worker
from api_client import ApiClient
from session import Session

class LoginView(QWidget):
    def __init__(self, navigator):
        super().__init__()
        self.navigator = navigator
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(15)

        title = QLabel("Fitness Advisor")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold; color: #F57C00;")
        
        subtitle = QLabel("Sign in to continue")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #888; font-size: 14px; margin-bottom: 20px;")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        self.email_input.setStyleSheet(self._input_style())
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setStyleSheet(self._input_style())

        self.login_btn = QPushButton("LOGIN")
        self.login_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.login_btn.setFixedHeight(45)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #F57C00;
                color: white;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #FB8C00;
            }
            QPushButton:pressed {
                background-color: #E65100;
            }
            QPushButton:disabled {
                background-color: #555;
                color: #888;
            }
        """)
        self.login_btn.clicked.connect(self.do_login)

        self.register_link = QPushButton("Don't have an account? Sign up")
        self.register_link.setCursor(QCursor(Qt.PointingHandCursor))
        self.register_link.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #F57C00;
                border: none;
                font-size: 13px;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        self.register_link.clicked.connect(self.navigator.show_register)

        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.email_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.login_btn)
        layout.addWidget(self.register_link)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        self.setLayout(layout)

    def _input_style(self):
        return """
            QLineEdit {
                padding: 10px;
                border-radius: 5px;
                border: 1px solid #555;
                background-color: #2b2b2b;
                color: white;
            }
            QLineEdit:focus {
                border: 2px solid #F57C00; /* Оранжевая обводка при фокусе */
            }
        """

    def do_login(self):
        email = self.email_input.text().strip()
        password = self.pass_input.text().strip()

        if not email or not password:
            QMessageBox.warning(self, "Validation", "Please fill in all fields")
            return

        self.login_btn.setDisabled(True)
        self.login_btn.setText("Signing in...")
        
        self.worker = Worker(self._login_request, email, password)
        self.worker.finished.connect(self.on_login_success)
        self.worker.error.connect(self.on_login_error)
        self.worker.start()

    def _login_request(self, email, password):
        return ApiClient.post("/auth/login", {"email": email, "password": password})

    def on_login_success(self, response):
        self.login_btn.setDisabled(False)
        self.login_btn.setText("LOGIN")

        if response and "access_token" in response:
            Session.set_tokens(
                response["access_token"], 
                response.get("refresh_token")
            )   
            if "user" in response:
                Session.set_user(response["user"])

            self.navigator.on_login_complete()
            
        else:
            QMessageBox.warning(self, "Error", "Invalid credentials or server error")

    def on_login_error(self, err_msg):
        self.login_btn.setDisabled(False)
        self.login_btn.setText("LOGIN")
        
        if "401" in err_msg:
             QMessageBox.warning(self, "Login Failed", "Incorrect email or password.")
        else:
             QMessageBox.critical(self, "Network Error", f"Failed to connect:\n{err_msg}")