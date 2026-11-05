
from PyQt5.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QSizePolicy,
)
from PyQt5.QtCore import Qt, pyqtSignal


class Sidebar(QFrame):
    page_changed = pyqtSignal(int)
    collapsed_changed = pyqtSignal(bool)

    EXPANDED_WIDTH = 230
    COLLAPSED_WIDTH = 68

    def __init__(self, parent=None):
        super().__init__(parent)

        self._collapsed = False
        self._active_page = 0

        self._pages = [
            ("⌂", "Dashboard"),
            ("◉", "Link Analysis"),
            ("▥", "Visualizations"),
        ]

        self._setup_ui()
        self._apply_styles()
        self.set_active_page(0)

    def _setup_ui(self):
        self.setObjectName("sidebar")
        self.setFixedWidth(self.EXPANDED_WIDTH)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 20, 10, 16)
        self.layout.setSpacing(6)

        # Branding
        self.brand_button = QLabel("SAT-LINK")
        self.brand_button.setObjectName("brandTitle")
        self.layout.addWidget(self.brand_button)

        self.subtitle = QLabel("Satellite Link Analysis")
        self.subtitle.setObjectName("brandSubtitle")
        self.layout.addWidget(self.subtitle)

        self.layout.addSpacing(28)

        # Navigation buttons
        self.nav_buttons = []

        for index, (icon, label) in enumerate(self._pages):
            button = self._create_nav_button(icon, label, index)
            self.nav_buttons.append(button)
            self.layout.addWidget(button)

        self.layout.addStretch()

        # Settings
        self.settings_button = self._create_nav_button(
            "⚙",
            "Settings",
            3,
        )
        self.nav_buttons.append(self.settings_button)
        self.layout.addWidget(self.settings_button)

        # Collapse button
        self.collapse_button = QPushButton("‹")
        self.collapse_button.setObjectName("collapseButton")
        self.collapse_button.setToolTip("Collapse sidebar")
        self.collapse_button.setFixedHeight(38)
        self.collapse_button.clicked.connect(self.toggle_collapsed)

        self.layout.addSpacing(8)
        self.layout.addWidget(self.collapse_button)

    def _create_nav_button(self, icon, label, index):
        button = QPushButton(f"{icon}   {label}")
        button.setObjectName("navButton")
        button.setCheckable(True)
        button.setAutoExclusive(True)
        button.setMinimumHeight(44)
        button.setCursor(Qt.PointingHandCursor)
        button.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed,
        )
        button.setToolTip(label)

        button.clicked.connect(
            lambda checked=False, i=index: self._on_page_clicked(i)
        )

        return button

    def _on_page_clicked(self, index):
        self.set_active_page(index)
        self.page_changed.emit(index)

    def set_active_page(self, index):
        if 0 <= index < len(self.nav_buttons):
            self._active_page = index
            self.nav_buttons[index].setChecked(True)

    def toggle_collapsed(self):
        self.set_collapsed(not self._collapsed)

    def set_collapsed(self, collapsed):
        if self._collapsed == collapsed:
            return

        self._collapsed = collapsed

        if collapsed:
            self.setFixedWidth(self.COLLAPSED_WIDTH)
        else:
            self.setFixedWidth(self.EXPANDED_WIDTH)

        self.brand_button.setText("SL" if collapsed else "SAT-LINK")

        self.subtitle.setVisible(not collapsed)

        for button, (icon, label) in zip(
            self.nav_buttons,
            self._pages + [("⚙", "Settings")],
        ):
            button.setText(icon if collapsed else f"{icon}   {label}")
            button.setToolTip(label)

        self.collapse_button.setText(
            "›" if collapsed else "‹"
        )

        self.collapse_button.setToolTip(
            "Expand sidebar" if collapsed else "Collapse sidebar"
        )

        self.collapsed_changed.emit(collapsed)

    def _apply_styles(self):
        self.setStyleSheet("""
            QFrame#sidebar {
                background-color: #181825;
                border: none;
            }

            QLabel#brandTitle {
                color: #cba6f7;
                font-size: 19px;
                font-weight: bold;
                padding-left: 8px;
            }

            QLabel#brandSubtitle {
                color: #a6adc8;
                font-size: 10px;
                padding-left: 8px;
            }

            QPushButton#navButton {
                color: #a6adc8;
                background-color: transparent;
                border: none;
                border-radius: 8px;
                padding: 10px;
                text-align: left;
                font-size: 13px;
            }

            QPushButton#navButton:hover {
                background-color: #313244;
                color: #cdd6f4;
            }

            QPushButton#navButton:checked {
                background-color: #313244;
                color: #cba6f7;
                font-weight: bold;
                border-left: 3px solid #cba6f7;
            }

            QPushButton#collapseButton {
                color: #a6adc8;
                background-color: transparent;
                border: none;
                border-radius: 8px;
                font-size: 20px;
            }

            QPushButton#collapseButton:hover {
                background-color: #313244;
                color: #cdd6f4;
            }
        """)
