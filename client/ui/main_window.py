from PySide6.QtWidgets import QMainWindow, QStackedWidget, QMessageBox
import config
from utils import Worker
from api_client import ApiClient
from session import Session

from ui.login_view import LoginView
from ui.register_view import RegisterView
from ui.onboarding_view import OnboardingView
from ui.dashboard_view import DashboardView

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(config.APP_NAME)
        self.resize(config.WINDOW_WIDTH, config.WINDOW_HEIGHT)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_view = LoginView(self)
        self.register_view = RegisterView(self)
        self.onboarding_view = OnboardingView(self)
        self.dashboard_view = DashboardView(self)

        self.stack.addWidget(self.login_view)
        self.stack.addWidget(self.register_view)
        self.stack.addWidget(self.onboarding_view)
        self.stack.addWidget(self.dashboard_view)

        self.show_login()

    def show_login(self):
        self.stack.setCurrentWidget(self.login_view)

    def show_register(self):
        self.stack.setCurrentWidget(self.register_view)

    def show_onboarding(self):
        self.stack.setCurrentWidget(self.onboarding_view)

    def show_dashboard(self):
        self.stack.setCurrentWidget(self.dashboard_view)
        
        self.dashboard_view.load_initial_data() 

    def logout(self):
        Session.clear()
        self.show_login()
        QMessageBox.information(self, "Logged Out", "You have been logged out.")


    def on_login_complete(self):
        self.check_worker = Worker(ApiClient.get, "/user/me")
        self.check_worker.finished.connect(self._handle_profile_check)
        self.check_worker.error.connect(self._handle_check_error)
        self.check_worker.start()

    def _handle_profile_check(self, user_data):
        Session.set_user(user_data)
        
        status = user_data.get("profile_status")
        
        if status == "complete":
            self._try_load_program()
        else:
            self.show_onboarding()

    def _handle_check_error(self, err):
        QMessageBox.critical(self, "Error", f"Failed to load profile: {err}")
        self.show_login()

    def _try_load_program(self):
        self.prog_worker = Worker(ApiClient.get, "/program/me")
        self.prog_worker.finished.connect(self._on_program_found)
        self.prog_worker.error.connect(self._on_program_not_found)
        self.prog_worker.start()

    def _on_program_found(self, program_data):
        self.show_dashboard()
        self.dashboard_view.load_program(program_data)

    def _on_program_not_found(self, err):
        self.show_onboarding()