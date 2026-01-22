from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout, QLineEdit, QPushButton, 
    QLabel, QComboBox, QMessageBox, QScrollArea, QFrame, QSpinBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

from utils import Worker
from api_client import ApiClient

class OnboardingView(QWidget):
    def __init__(self, navigator):
        super().__init__()
        self.navigator = navigator
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        content_widget = QWidget()
        self.layout = QVBoxLayout(content_widget)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(20)

        header = QLabel("Setup Profile")
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #F57C00; margin-bottom: 10px;")
        header.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(header)

        stats_group = self._create_group_label("Body Stats")
        self.layout.addWidget(stats_group)

        self.form_stats = QFormLayout()
        self.form_stats.setSpacing(10)
        
        self.gender_input = QComboBox()
        self.gender_input.addItems(["male", "female"])
        self.gender_input.setStyleSheet(self._combo_style())

        self.weight_input = QSpinBox()
        self.weight_input.setRange(30, 200)
        self.weight_input.setValue(70)
        self.weight_input.setSuffix(" kg")
        self.weight_input.setStyleSheet(self._input_style())

        self.height_input = QSpinBox()
        self.height_input.setRange(100, 250)
        self.height_input.setValue(175)
        self.height_input.setSuffix(" cm")
        self.height_input.setStyleSheet(self._input_style())

        self.age_input = QSpinBox()
        self.age_input.setRange(10, 100)
        self.age_input.setValue(25)
        self.age_input.setStyleSheet(self._input_style())
        
        self.activity_input = QComboBox()
        self.activity_input.addItems(["sedentary", "light", "moderate", "very_active"])
        self.activity_input.setStyleSheet(self._combo_style())

        self.form_stats.addRow("Gender:", self.gender_input)
        self.form_stats.addRow("Weight:", self.weight_input)
        self.form_stats.addRow("Height:", self.height_input)
        self.form_stats.addRow("Age:", self.age_input)
        self.form_stats.addRow("Activity:", self.activity_input)
        self.layout.addLayout(self.form_stats)

        settings_group = self._create_group_label("Workout Preferences")
        self.layout.addWidget(settings_group)

        self.form_settings = QFormLayout()
        
        self.goal_input = QComboBox()
        self.goal_input.addItems(["lose_weight", "maintain", "gain_muscle"])
        self.goal_input.setStyleSheet(self._combo_style())

        self.exp_input = QComboBox()
        self.exp_input.addItems(["beginner", "intermediate", "advanced"])
        self.exp_input.setStyleSheet(self._combo_style())

        self.equip_input = QComboBox()
        self.equip_input.addItem("Gym (All Equipment)", "gym")
        self.equip_input.addItem("Home (Dumbbells)", "home_with_gear")
        self.equip_input.addItem("Home (No Equipment)", "home_no_gear")
        self.equip_input.setStyleSheet(self._combo_style())

        self.days_input = QSpinBox()
        self.days_input.setRange(1, 7)
        self.days_input.setValue(3)
        self.days_input.setSuffix(" days/week")
        self.days_input.setStyleSheet(self._input_style())

        self.form_settings.addRow("Goal:", self.goal_input)
        self.form_settings.addRow("Experience:", self.exp_input)
        self.form_settings.addRow("Equipment:", self.equip_input)
        self.form_settings.addRow("Frequency:", self.days_input)
        self.layout.addLayout(self.form_settings)

        self.save_btn = QPushButton("GENERATE PROGRAM")
        self.save_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.save_btn.setFixedHeight(50)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #F57C00;
                color: white;
                font-weight: bold;
                font-size: 16px;
                border-radius: 8px;
                margin-top: 20px;
            }
            QPushButton:hover { background-color: #FB8C00; }
        """)
        self.save_btn.clicked.connect(self.do_save)
        self.layout.addWidget(self.save_btn)

        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

    def _create_group_label(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet("font-size: 16px; font-weight: bold; color: #ddd; border-bottom: 1px solid #444; padding-bottom: 5px;")
        return lbl

    def _input_style(self):
        return "padding: 5px; background: #333; color: white; border: 1px solid #555; border-radius: 4px;"

    def _combo_style(self):
        return """
            QComboBox { padding: 5px; background: #333; color: white; border: 1px solid #555; border-radius: 4px; }
            QComboBox::drop-down { border: 0px; }
        """

    def do_save(self):
        stats_data = {
            "gender": self.gender_input.currentText(),
            "weight": float(self.weight_input.value()),
            "height": float(self.height_input.value()),
            "age": int(self.age_input.value())
        }

        equip_val = self.equip_input.currentData() 
        
        settings_data = {
            "goal": self.goal_input.currentText(),
            "activity_level": self.activity_input.currentText(),
            "experience": self.exp_input.currentText(),
            "equipment": equip_val,
            "days_per_week": int(self.days_input.value())
        }

        self.save_btn.setDisabled(True)
        self.save_btn.setText("Saving Profile...")

        self.worker = Worker(self._save_chain, stats_data, settings_data)
        self.worker.finished.connect(self.on_save_success)
        self.worker.error.connect(self.on_save_error)
        self.worker.start()

    def _save_chain(self, stats, settings):
        ApiClient.post("/user/onboarding/stats", stats)
        
        ApiClient.post("/user/onboarding/settings", settings)
        
        ApiClient.post("/program/generate", {}) 
        
        return True

    def on_save_success(self, _):
        self.save_btn.setDisabled(False)
        self.save_btn.setText("GENERATE PROGRAM")
        QMessageBox.information(self, "Success", "Profile setup complete!")
        
        self.navigator.show_dashboard()

    def on_save_error(self, err_msg):
        self.save_btn.setDisabled(False)
        self.save_btn.setText("GENERATE PROGRAM")
        QMessageBox.critical(self, "Error", f"Failed to save profile:\n{err_msg}")