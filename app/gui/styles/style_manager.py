from pathlib import Path

from PyQt5.QtWidgets import QApplication


class StyleManager:
    def __init__(self, icons_dir):
        self.icons_dir = Path(icons_dir)
        self.themes_dir = Path(__file__).parent / "themes"
        self.current_theme = None
    
    def apply_theme(self, theme="light"):
        stylesheet_path = self.themes_dir / f"{theme}.qss"

        stylesheet = stylesheet_path.read_text(encoding="utf-8")

        stylesheet = stylesheet.replace(
            "__ICONS_DIR__",
            self.icons_dir.as_posix()
        )

        app = QApplication.instance()
        app.setStyleSheet(stylesheet)