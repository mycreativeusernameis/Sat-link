from PyQt5.QtWidgets import QVBoxLayout, QWidget


class VisualizationManager:
    """Manages lazy loading & refresh state of visualization tabs."""
    def __init__(self, tabs, tab_definitions, refresh_callback):
        self.tabs = tabs
        self.tab_definitions = tab_definitions
        self.refresh_callback = refresh_callback

        self.built = {}
        self.dirty = {}

    def initialize(self, initial_index=0):
        for index, (label, _creator) in enumerate(self.tab_definitions):
            placeholder = QWidget()
            placeholder.setLayout(QVBoxLayout())

            self.tabs.addTab(placeholder, label)
            self.built[index] = False
            self.dirty[index] = False

        self.ensure_built(initial_index)

    def ensure_built(self, index):
        """Build a tab only once, replacing its placeholder."""
        if self.built.get(index, False): 
            return

        label, creator = self.tab_definitions[index]
        widget = creator()

        previous_signal_state = self.tabs.blockSignals(True)

        try:
            current_index = self.tabs.currentIndex()
            old_widget = self.tabs.widget(index)

            self.tabs.removeTab(index)
            self.tabs.insertTab(index, widget, label)

            if old_widget is not None:
                old_widget.deleteLater()

            self.built[index] = True
            self.tabs.setCurrentIndex(current_index)
        
        finally:
            self.tabs.blockSignals(previous_signal_state)

    def mark_all_dirty(self):
        """Mark every inactive tab as needing a refresh."""
        current_index = self.tabs.currentIndex()

        for index in self.dirty:
            if index != current_index:
                self.dirty[index] = True

    def on_tab_change(self, index):
        if index < 0: return

        self.ensure_built(index)

        if self.dirty.get(index, False):
            self.refresh_callback(index)
            self.dirty[index] = False