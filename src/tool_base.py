from PySide6.QtWidgets import QWidget

class ToolBase(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

    def get_name(self):
        """
        Override in each tool.
        Return the display name that shows in the sidebar.
        """
        return "Unnamed Tool"