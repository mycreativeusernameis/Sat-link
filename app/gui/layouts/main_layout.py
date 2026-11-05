from PyQt5.QtWidgets import (
    QHBoxLayout,
    QStackedWidget,
    QWidget,
)

from gui.components.sidebar import Sidebar


class MainLayout(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.pages = QStackedWidget()

        layout.addWidget(self.sidebar)
        layout.addWidget(self.pages, 1)

        self.sidebar.page_changed.connect(
            self.set_current_page
        )

    def add_page(self, widget):
        return self.pages.addWidget(widget)

    def set_current_page(self, index):
        self.pages.setCurrentIndex(index)
        self.sidebar.set_active_page(index)

    def set_active_page(self, index):
        self.sidebar.set_active_page(index)