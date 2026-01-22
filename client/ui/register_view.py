from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, 
    QLabel, QMessageBox, QSpacerItem, QSizePolicy
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

from utils import Worker
from api_client import ApiClient

class RegisterView(QWidget):
    def __init__(self, navigator):
        super().__init__()
        self.navigator = navigator
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(15)

        title = QLabel("Create Account")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 26px; font-weight: bold; color: #F57C00;")
        
        subtitle = QLabel("Join us to start your journey")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #888; font-size: 14px; margin-bottom: 10px;")

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setStyleSheet(self._input_style())

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email Address")
        self.email_input.setStyleSheet(self._input_style())
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setStyleSheet(self._input_style())

        self.confirm_input = QLineEdit()
        self.confirm_input.setPlaceholderText("Confirm Password")
        self.confirm_input.setEchoMode(QLineEdit.Password)
        self.confirm_input.setStyleSheet(self._input_style())

        self.reg_btn = QPushButton("SIGN UP")
        self.reg_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.reg_btn.setFixedHeight(45)
        self.reg_btn.setStyleSheet("""
            QPushButton {
                background-color: #F57C00;
                color: white;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #FB8C00; }
            QPushButton:pressed { background-color: #E65100; }
            QPushButton:disabled { background-color: #555; color: #888; }
        """)
        self.reg_btn.clicked.connect(self.do_register)

        self.login_link = QPushButton("Already have an account? Login")
        self.login_link.setCursor(QCursor(Qt.PointingHandCursor))
        self.login_link.setStyleSheet("""
            QPushButton {
                background: transparent; color: #F57C00; border: none; font-size: 13px;
            }
            QPushButton:hover { text-decoration: underline; }
        """)
        self.login_link.clicked.connect(self.navigator.show_login)

        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.username_input)
        layout.addWidget(self.email_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.confirm_input)
        layout.addWidget(self.reg_btn)
        layout.addWidget(self.login_link)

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
                border: 2px solid #F57C00;
            }
        """

    def do_register(self):
        username = self.username_input.text().strip()
        email = self.email_input.text().strip()
        password = self.pass_input.text().strip()
        confirm = self.confirm_input.text().strip()

        if not username or not email or not password:
            QMessageBox.warning(self, "Validation", "Please fill all fields")
            return
        
        if len(password) < 6:
            QMessageBox.warning(self, "Validation", "Password must be at least 6 chars")
            return

        if password != confirm:
            QMessageBox.warning(self, "Validation", "Passwords do not match")
            return

        self.reg_btn.setDisabled(True)
        self.reg_btn.setText("Creating Account...")

        payload = {
            "username": username,
            "email": email,
            "password": password
        }

        self.worker = Worker(ApiClient.post, "/auth/register", payload)
        self.worker.finished.connect(self.on_reg_success)
        self.worker.error.connect(self.on_reg_error)
        self.worker.start()

    def on_reg_success(self, response):
        self.reg_btn.setDisabled(False)
        self.reg_btn.setText("SIGN UP")

        QMessageBox.information(self, "Success", "Account created successfully!\nPlease login.")
        
        self.navigator.show_login()

    def on_reg_error(self, err_msg):
        self.reg_btn.setDisabled(False)
        self.reg_btn.setText("SIGN UP")

        if "409" in err_msg:
             QMessageBox.warning(self, "Error", "This email is already registered.")
        else:
             QMessageBox.critical(self, "Registration Failed", f"Error: {err_msg}")