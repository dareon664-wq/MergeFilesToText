import os
import sys
import winreg
from pathlib import Path
from PySide6.QtCore import Qt, QProcess
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QApplication, QWidget, QFrame, QVBoxLayout,
    QHBoxLayout, QLabel, QPushButton, QLineEdit, QFileDialog, QProgressBar)
from merge_files_ui import STYLESHEET

DEFAULT = Path(os.environ["LOCALAPPDATA"]) / "Programs" / "MergeFilesToText"
UNINSTALL_KEY = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\MergeFilesToText_is1"

def previous_location():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, UNINSTALL_KEY) as key:
            return Path(winreg.QueryValueEx(key, "InstallLocation")[0])
    except OSError:
        return None

class Setup(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Merge Files to Text — Installer")
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setMinimumWidth(620)
        self.setStyleSheet(STYLESHEET + """
            QLabel { color: #e6edf7; }
            QFrame#Instructions { background: #0e1218; border: 1px solid #212834; border-radius: 10px; }
        """)
        self.drag = None
        self.process = QProcess(self)
        self.process.finished.connect(self.finished)
        self.process.errorOccurred.connect(self.failed)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        shell = QFrame(objectName="AppShell")
        outer.addWidget(shell)
        layout = QVBoxLayout(shell)
        layout.setContentsMargins(0, 0, 0, 0)
        bar = QFrame(objectName="TopBar")
        bar.setFixedHeight(48)
        bar.mousePressEvent = self.press
        bar.mouseMoveEvent = self.move_bar
        top = QHBoxLayout(bar)
        top.addWidget(QLabel("MERGE FILES TO TEXT", objectName="TitleText"))
        top.addWidget(QLabel("Installer", objectName="SubPathText"))
        top.addStretch()
        minimize = QPushButton("—", objectName="WinBtn")
        minimize.setFixedSize(30, 30)
        minimize.clicked.connect(self.showMinimized)
        top.addWidget(minimize)
        self.close_button = QPushButton("✕", objectName="CloseWinBtn")
        self.close_button.setFixedSize(30, 30)
        self.close_button.clicked.connect(self.close)
        top.addWidget(self.close_button)
        layout.addWidget(bar)
        body = QVBoxLayout()
        body.setContentsMargins(22, 20, 22, 20)
        body.setSpacing(14)
        layout.addLayout(body)
        heading = QLabel("Merge Files to Text")
        heading.setStyleSheet("font-size: 23px; font-weight: 700; color: #f3f6fa;")
        body.addWidget(heading)
        body.addWidget(QLabel("Version 1.0.1", objectName="SubPathText"))
        body.addWidget(QLabel("Installation location", objectName="FieldLabel"))
        pathrow = QHBoxLayout()
        self.path = QLineEdit(str(previous_location() or DEFAULT), objectName="OutputNameInput")
        pathrow.addWidget(self.path, 1)
        self.browse = QPushButton("Browse")
        self.browse.setProperty("class", "PillBtn")
        self.browse.clicked.connect(self.choose)
        pathrow.addWidget(self.browse)
        body.addLayout(pathrow)
        instructions = QFrame(objectName="Instructions")
        info = QVBoxLayout(instructions)
        info.setContentsMargins(15, 14, 15, 14)
        info.setSpacing(9)
        info.addWidget(QLabel("HOW TO USE", objectName="SideTitleText"))
        for line in ("1. Right-click a folder or empty space inside it.",
                     "2. Select Merge Files to Text.",
                     "3. Choose your files and click Merge."):
            info.addWidget(QLabel(line))
        info.addWidget(QLabel('Windows 11: Select "Show more options" if needed.', objectName="SubPathText"))
        body.addWidget(instructions)
        self.status = QLabel("Ready to install.", objectName="StatusText")
        self.status.setWordWrap(True)
        body.addWidget(self.status)
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        body.addWidget(self.progress)
        footer = QHBoxLayout()
        footer.addWidget(QLabel("No administrator privileges required.", objectName="SubPathText"))
        footer.addStretch()
        self.install = QPushButton("Install", objectName="PrimaryBtn")
        self.install.clicked.connect(self.start)
        footer.addWidget(self.install)
        body.addLayout(footer)

    def press(self, event):
        if event.button() == Qt.LeftButton:
            self.drag = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def move_bar(self, event):
        if self.drag is not None and event.buttons() & Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag)

    def choose(self):
        selected = QFileDialog.getExistingDirectory(self, "Choose parent folder", str(Path(self.path.text()).parent))
        if selected:
            self.path.setText(str(Path(selected) / "MergeFilesToText"))

    def busy(self, value):
        self.path.setEnabled(not value)
        self.browse.setEnabled(not value)
        self.close_button.setEnabled(not value)
        self.install.setEnabled(not value)

    def closeEvent(self, event):
        if self.process.state() != QProcess.ProcessState.NotRunning:
            event.ignore()
        else:
            event.accept()

    def start(self):
        try:
            target = Path(self.path.text().strip())
            if not target.is_absolute() or target == Path(target.anchor):
                raise ValueError("Choose an absolute, dedicated installation folder.")
            old = previous_location()
            if old and target.resolve() != old.resolve():
                raise ValueError("Uninstall the existing version before changing its location.")
            if target.exists() and (not target.is_dir() or (any(target.iterdir()) and not old)):
                raise ValueError("Choose an empty folder or the existing installation folder.")
            engine = Path(getattr(sys, "_MEIPASS", Path(__file__).parent)) / "install-engine.exe"
            if not engine.is_file():
                raise ValueError("Installer payload is missing.")
            self.busy(True)
            self.progress.setRange(0, 0)
            self.status.setText("Installing application and Explorer integration…")
            self.process.setProgram(str(engine))
            self.process.setArguments(["/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/SP-", "/DIR=" + str(target)])
            self.process.start()
        except (OSError, ValueError) as exc:
            self.status.setText(str(exc))

    def failed(self, error):
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        self.status.setText("Installation error: " + self.process.errorString())
        self.busy(False)

    def finished(self, code, status):
        self.progress.setRange(0, 100)
        if code == 0 and status == QProcess.ExitStatus.NormalExit:
            self.progress.setValue(100)
            self.status.setText("Successfully installed! Right-click a folder to get started.")
            self.close_button.setEnabled(True)
            self.install.setEnabled(True)
            self.install.setText("Finish")
            self.install.clicked.disconnect()
            self.install.clicked.connect(self.close)
        else:
            self.progress.setValue(0)
            self.status.setText(f"Installation failed (exit code {code}). Check the destination and try again.")
            self.busy(False)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = Setup()
    window.show()
    sys.exit(app.exec())
