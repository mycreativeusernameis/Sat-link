import os
import sys

from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication, QSplashScreen

from gui.core.splash_screen import create_splash_screen
from gui.utils.app_paths import get_resource_path
from main_advanced import SatelliteSimulatorGUIAdvanced


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Sat-Link")
    app.setApplicationDisplayName("Sat-Link")
    app.setStyle('Fusion')

    icon_path = get_resource_path("satellite_icon.ico")
    if os.path.isfile(icon_path):
        app_icon = QIcon(icon_path)
        app.setWindowIcon(app_icon)
    else:
        app_icon = None

    # Show splash screen
    splash_pix = create_splash_screen()
    splash = QSplashScreen(splash_pix)
    splash.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)
    splash.show()

    # Process events to show splash immediately
    app.processEvents()

    # Simulate loading time
    QTimer.singleShot(2000, lambda: None)
    for i in range(20):
        QTimer.singleShot(i * 100, lambda: app.processEvents())

    # Create and show main window
    window = SatelliteSimulatorGUIAdvanced()
    if app_icon is not None:
        window.setWindowIcon(app_icon)

    # Close splash and show window
    QTimer.singleShot(2000, lambda: (splash.close(), window.show()))

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
