try:
    from PyQt5.QtCore import QSettings, QStandardPaths, QUuid, Qt
    from PyQt5.QtGui import QIcon, QPixmap
    from PyQt5.QtWidgets import (
        QApplication,
        QCheckBox,
        QComboBox,
        QDialog,
        QDialogButtonBox,
        QFileDialog,
        QFormLayout,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QListWidget,
        QListWidgetItem,
        QPushButton,
        QSpinBox,
        QVBoxLayout,
        QWidget,
    )

    QT_BINDING = "PyQt5"
except ImportError:
    from PyQt6.QtCore import QSettings, QStandardPaths, QUuid, Qt
    from PyQt6.QtGui import QIcon, QPixmap
    from PyQt6.QtWidgets import (
        QApplication,
        QCheckBox,
        QComboBox,
        QDialog,
        QDialogButtonBox,
        QFileDialog,
        QFormLayout,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QListWidget,
        QListWidgetItem,
        QPushButton,
        QSpinBox,
        QVBoxLayout,
        QWidget,
    )

    QT_BINDING = "PyQt6"


def _enum(owner, scope, name):
    try:
        return getattr(getattr(owner, scope), name)
    except AttributeError:
        return getattr(owner, name)


def _number(member):
    return getattr(member, "value", member)


ALIGN_RIGHT = _enum(Qt, "AlignmentFlag", "AlignRight")
USER_ROLE = _number(_enum(Qt, "ItemDataRole", "UserRole"))
CHECKED = _enum(Qt, "CheckState", "Checked")
UNCHECKED = _enum(Qt, "CheckState", "Unchecked")
DIALOG_OK = _enum(QDialogButtonBox, "StandardButton", "Ok")
DIALOG_CANCEL = _enum(QDialogButtonBox, "StandardButton", "Cancel")
FRAME_HLINE = _number(_enum(QFrame, "Shape", "HLine"))
FRAME_SUNKEN = _number(_enum(QFrame, "Shadow", "Sunken"))
APP_DATA_LOCATION = _enum(
    QStandardPaths, "StandardLocation", "AppDataLocation")
UUID_WITHOUT_BRACES = _enum(QUuid, "StringFormat", "WithoutBraces")

__all__ = [
    "ALIGN_RIGHT",
    "APP_DATA_LOCATION",
    "CHECKED",
    "DIALOG_CANCEL",
    "DIALOG_OK",
    "FRAME_HLINE",
    "FRAME_SUNKEN",
    "QApplication",
    "QCheckBox",
    "QComboBox",
    "QDialog",
    "QDialogButtonBox",
    "QFileDialog",
    "QFormLayout",
    "QFrame",
    "QGroupBox",
    "QHBoxLayout",
    "QIcon",
    "QLabel",
    "QLineEdit",
    "QListWidget",
    "QListWidgetItem",
    "QPixmap",
    "QPushButton",
    "QSettings",
    "QSpinBox",
    "QStandardPaths",
    "QT_BINDING",
    "QUuid",
    "QVBoxLayout",
    "QWidget",
    "UNCHECKED",
    "USER_ROLE",
    "UUID_WITHOUT_BRACES",
]
