import sys
import os
import subprocess
import configparser
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, 
                             QVBoxLayout, QPushButton, QLabel, QFrame, 
                             QTreeView, QFileSystemModel, QSplitter)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

class PaperlessCommander(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Paperless Commander 2026")
        self.resize(1100, 650)
        
        # PFAD ZUM HINTERGRUND & LOGO
        bg_path = "/home/kiste78A/Bilder/icon/Weltkarte.png"
        logo_path = "/home/kiste78A/Bilder/icon/Weltkugel.png" # Dein Weltkugel-Pfad
        
        self.setWindowIcon(QIcon(logo_path))

        # --- STYLING (Hintergrundbild & Glas-Effekt) ---
        # Wir legen das Bild auf das zentrale Widget
        self.setStyleSheet(f"""
            QMainWindow {{
                background-image: url("{bg_path}");
                background-repeat: no-repeat;
                background-position: center;
                background-attachment: fixed;
            }}
            QFrame#GlassPanel {{
                background-color: rgba(30, 30, 30, 180); /* Dunkles Glas */
                border-radius: 15px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }}
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                color: white;
                padding: 10px;
                border-radius: 5px;
            }}
            QPushButton:hover {{
                background-color: rgba(52, 152, 219, 0.3);
            }}
            QLabel {{
                color: white;
            }}
        """)

        # HAUPT-LAYOUT
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # --- LINKS: DER ORDNER-BAUM ---
        tree_container = QFrame()
        tree_container.setObjectName("GlassPanel") # Nutzt das Glas-Styling von oben
        tree_layout = QVBoxLayout(tree_container)
        
        self.model = QFileSystemModel()
        self.model.setRootPath(os.path.expanduser("~"))
        
        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.index(os.path.expanduser("~")))
        self.tree.setColumnWidth(0, 250)
        self.tree.setStyleSheet("background: transparent; border: none; color: white;")
        
        tree_layout.addWidget(QLabel("📂 DATEI-EXPLORER"))
        tree_layout.addWidget(self.tree)

        # --- RECHTS: DASHBOARD ---
        right_container = QFrame()
        right_container.setObjectName("GlassPanel")
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(30, 20, 30, 20)

        # Info & Buttons (wie vorher, aber im Glas-Look)
        self.lbl_status_top = QLabel("<b>DMS STRATEGIE-ZENTRALE</b>")
        self.lbl_status_top.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.btn_run = QPushButton("▶️ WÄCHTER AKTIVIEREN")
        self.btn_run.setFixedHeight(80)
        self.btn_run.setStyleSheet("font-weight: bold; font-size: 16px; background-color: rgba(46, 204, 113, 0.3);")

        # ... (Rest der Logik bleibt gleich) ...
        
        right_layout.addWidget(self.lbl_status_top)
        right_layout.addStretch()
        right_layout.addWidget(self.btn_run)
        right_layout.addStretch()

        splitter.addWidget(tree_container)
        splitter.addWidget(right_container)
        main_layout.addWidget(splitter)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PaperlessCommander()
    window.show()
    sys.exit(app.exec())
