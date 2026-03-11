import sys
import os
import subprocess
import configparser
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout,
                             QVBoxLayout, QPushButton, QLabel, QFrame,
                             QTreeView, QSplitter)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QFileSystemModel

class PaperlessCommander(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- 1. KONFIGURATION & OPTIK ---
        self.setWindowTitle("Paperless Commander 2026")
        self.resize(1200, 750)

        icon_path = "/home/kiste78A/Bilder/icon/Weltkugel.png"
        bg_path = "/home/kiste78A/Bilder/icon/Weltkarte.png"

        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        # --- 2. STYLING ---
        self.setStyleSheet(f"""
            QMainWindow {{
                background-image: url("{bg_path}");
                background-repeat: no-repeat;
                background-position: center;
                background-color: #121212;
            }}
            QFrame#GlassPanel {{
                background-color: rgba(25, 25, 25, 215);
                border-radius: 15px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }}
            QTreeView {{
                background: transparent;
                border: none;
                color: #ecf0f1;
            }}
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.15);
                color: white;
                padding: 10px;
                border-radius: 8px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: rgba(52, 152, 219, 0.3);
                border: 1px solid #3498db;
            }}
            QLabel {{ color: white; }}
        """)

        # --- 3. SETTINGS LADEN ---
        self.config_file = os.path.expanduser("~/.paperless_commander.ini")
        self.load_settings()
        self.watch_process = None

        # --- 4. UI AUFBAU ---
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Explorer
        tree_container = QFrame()
        tree_container.setObjectName("GlassPanel")
        tree_layout = QVBoxLayout(tree_container)
        self.model = QFileSystemModel()
        self.model.setRootPath("/")
        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.index(os.path.expanduser("~")))
        tree_layout.addWidget(QLabel("📂 SYSTEM EXPLORER"))
        tree_layout.addWidget(self.tree)

        # Mission Control
        right_container = QFrame()
        right_container.setObjectName("GlassPanel")
        right_container.setFixedWidth(420)
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(25, 25, 25, 25)
        right_layout.setSpacing(15)

        title = QLabel("🌍 MISSION CONTROL")
        title.setStyleSheet("font-size: 20px; font-weight: bold; color: #f1c40f;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(title)

        info_box = QFrame()
        info_box.setStyleSheet("background-color: rgba(0, 0, 0, 0.4); border-radius: 10px; padding: 15px;")
        info_layout = QVBoxLayout(info_box)
        self.lbl_source = QLabel(f"📥 <b>Eingang:</b><br>{self.source_path}")
        self.lbl_target = QLabel(f"📂 <b>Ziel:</b><br>{self.target_path}")
        self.lbl_source.setWordWrap(True)
        self.lbl_target.setWordWrap(True)
        info_layout.addWidget(self.lbl_source)
        info_layout.addSpacing(10)
        info_layout.addWidget(self.lbl_target)
        right_layout.addWidget(info_box)

        btn_src = QPushButton("Eingang setzen")
        btn_src.clicked.connect(self.set_source_from_tree)
        right_layout.addWidget(btn_src)

        btn_trg = QPushButton("Ziel setzen")
        btn_trg.clicked.connect(self.set_target_from_tree)
        right_layout.addWidget(btn_trg)

        self.btn_run = QPushButton("▶️ WÄCHTER AKTIVIEREN")
        self.btn_run.setFixedHeight(85)
        self.btn_run.setStyleSheet("background-color: rgba(46, 204, 113, 0.15); border: 2px solid #2ecc71; font-size: 16px;")
        self.btn_run.clicked.connect(self.toggle_service)
        right_layout.addWidget(self.btn_run)

        self.status_label = QLabel("STATUS: 🔴 STANDBY")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(self.status_label)

        right_layout.addStretch()

        btn_git = QPushButton("☁️ GitHub Cloud Sync")
        btn_git.clicked.connect(self.run_git_sync)
        right_layout.addWidget(btn_git)

        splitter.addWidget(tree_container)
        splitter.addWidget(right_container)
        main_layout.addWidget(splitter)

    # --- LOGIK ---
    def set_source_from_tree(self):
        index = self.tree.currentIndex()
        if index.isValid():
            path = self.model.filePath(index)
            if os.path.isdir(path):
                self.source_path = path
                self.lbl_source.setText(f"📥 <b>Eingang:</b><br>{path}")
                self.save_settings()

    def set_target_from_tree(self):
        index = self.tree.currentIndex()
        if index.isValid():
            path = self.model.filePath(index)
            if os.path.isdir(path):
                self.target_path = path
                self.lbl_target.setText(f"📂 <b>Ziel:</b><br>{path}")
                self.save_settings()

    def load_settings(self):
        config = configparser.ConfigParser()
        if os.path.exists(self.config_file):
            config.read(self.config_file)
            self.source_path = config.get("Paths", "source", fallback=os.path.expanduser("~/dms_Eingang"))
            self.target_path = config.get("Paths", "target", fallback=os.path.expanduser("~/paperless"))
        else:
            self.source_path = os.path.expanduser("~/dms_Eingang")
            self.target_path = os.path.expanduser("~/paperless")

    def save_settings(self):
        config = configparser.ConfigParser()
        config["Paths"] = {"source": self.source_path, "target": self.target_path}
        with open(self.config_file, "w") as f:
            config.write(f)

    def toggle_service(self):
        if self.watch_process is None:
            cmd = f"inotifywait -m '{self.source_path}' -e create -e moved_to | while read d a f; do mv '{self.source_path}/$f' '{self.target_path}/'; done"
            self.watch_process = subprocess.Popen(cmd, shell=True, preexec_fn=os.setsid)
            self.status_label.setText("STATUS: 🟢 AKTIV")
            self.btn_run.setText("⏹️ WÄCHTER STOPPEN")
        else:
            os.killpg(os.getpgid(self.watch_process.pid), 15)
            self.watch_process = None
            self.status_label.setText("STATUS: 🔴 STANDBY")
            self.btn_run.setText("▶️ WÄCHTER AKTIVIEREN")

    def run_git_sync(self):
        subprocess.run("git add . && git commit -m 'Release 2026' && git push", shell=True)
        self.status_label.setText("STATUS: ✅ GITHUB SYNC OK")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = PaperlessCommander()
    window.show()
    sys.exit(app.exec())
