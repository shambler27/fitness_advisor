from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea, 
    QFrame, QPushButton
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

from utils import Worker
from api_client import ApiClient

class DashboardView(QWidget):
    def __init__(self, navigator):
        super().__init__()
        self.navigator = navigator
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        header_bar = QWidget()
        header_bar.setStyleSheet("background-color: #222; border-bottom: 2px solid #F57C00;")
        hb_layout = QHBoxLayout(header_bar)
        
        app_title = QLabel("MY WORKOUT")
        app_title.setStyleSheet("font-weight: bold; font-size: 16px; color: #F57C00;")
        
        self.logout_btn = QPushButton("Logout")
        self.logout_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logout_btn.setStyleSheet("background: transparent; color: #888; border: none;")
        self.logout_btn.clicked.connect(self.navigator.logout)

        hb_layout.addWidget(app_title)
        hb_layout.addStretch()
        hb_layout.addWidget(self.logout_btn)
        
        main_layout.addWidget(header_bar)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; }")

        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(15, 20, 15, 20)
        self.content_layout.setSpacing(20)

        self.loading_label = QLabel("Loading your program...")
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setStyleSheet("color: #666; font-size: 14px;")
        self.content_layout.addWidget(self.loading_label)

        scroll.setWidget(self.content_widget)
        main_layout.addWidget(scroll)

        footer = QWidget()
        footer_layout = QHBoxLayout(footer)
        
        self.refresh_btn = QPushButton("Generate New")
        self.refresh_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #333; color: white; border: 1px solid #555;
                padding: 8px 15px; border-radius: 4px;
            }
            QPushButton:hover { background-color: #444; border-color: #F57C00; }
        """)
        self.refresh_btn.clicked.connect(self.do_regenerate)

        footer_layout.addStretch()
        footer_layout.addWidget(self.refresh_btn)
        
        main_layout.addWidget(footer)
        self.setLayout(main_layout)

    def load_program(self, program_data):
        self._clear_layout()

        if not program_data:
            self.content_layout.addWidget(QLabel("No active program found."))
            return

        prog_name = program_data.get("name", "Training Plan")
        name_lbl = QLabel(prog_name)
        name_lbl.setAlignment(Qt.AlignCenter)
        name_lbl.setStyleSheet("font-size: 22px; font-weight: bold; color: white; margin-bottom: 10px;")
        self.content_layout.addWidget(name_lbl)

        days = program_data.get("days", [])
        for day in days:
            card = self._create_day_card(day)
            self.content_layout.addWidget(card)
        
        self.content_layout.addStretch()

    def _create_day_card(self, day_data):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #2b2b2b;
                border-radius: 8px;
                border: 1px solid #3d3d3d;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(10)

        header = QLabel(day_data.get("name", "Day"))
        header.setStyleSheet("font-weight: bold; font-size: 16px; color: #F57C00; border: none; background: transparent;")
        card_layout.addWidget(header)
        
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: #444;")
        card_layout.addWidget(line)

        exercises = day_data.get("exercises", [])
        for ex in exercises:
            ex_data = ex.get("exercise_data", {})
            schemes = ex.get("schemes", [])
            
            row = QWidget()
            row.setStyleSheet("border: none; background: transparent;")
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)

            name_lbl = QLabel(f"• {ex_data.get('name', 'Unknown')}")
            name_lbl.setStyleSheet("font-size: 14px; color: #ddd;")
            
            sets_text = "3x10"
            if schemes:
                s = schemes[0]
                sets_text = f"{s.get('count')} x {s.get('reps')}"
            
            sets_lbl = QLabel(sets_text)
            sets_lbl.setStyleSheet("font-weight: bold; color: #aaa; font-size: 13px;")

            row_layout.addWidget(name_lbl)
            row_layout.addStretch()
            row_layout.addWidget(sets_lbl)
            
            card_layout.addWidget(row)

        return card

    def _clear_layout(self):
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def do_regenerate(self):
        self.refresh_btn.setDisabled(True)
        self.refresh_btn.setText("Generating...")
        
        self.regen_worker = Worker(ApiClient.post, "/program/generate", {})
        self.regen_worker.finished.connect(self.on_regen_success)
        self.regen_worker.start()

    def load_initial_data(self):
        self.refresh_btn.setDisabled(True)
        self.loader = Worker(ApiClient.get, "/program/me")
        self.loader.finished.connect(self.on_load_success)
        self.loader.start()

    def on_load_success(self, data):
        self.refresh_btn.setDisabled(False)
        self.load_program(data)

    def on_regen_success(self, _):
        self.refresh_btn.setDisabled(False)
        self.refresh_btn.setText("Generate New")
        self.load_initial_data()
