import os
import sys
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import QApplication

from database import DatabaseManager
from login_window import LoginWindow
from styles import APP_QSS


def ensure_placeholder_image(path: str = "picture.png"):
    """Создаёт заглушку picture.png, если она отсутствует в корне проекта."""
    if os.path.exists(path):
        return
    pixmap = QPixmap(120, 120)
    pixmap.fill(QColor("#E2E8F0"))
    painter = QPainter(pixmap)
    painter.setPen(QColor("#475569"))
    painter.drawRect(1, 1, 117, 117)
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "Нет фото")
    painter.end()
    pixmap.save(path, "PNG")


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)

    ensure_placeholder_image("picture.png")

    db_manager = DatabaseManager(db_path="shop.db", data_dir="data")
    if not db_manager.connect():
        sys.exit(1)

    if not db_manager.init_database():
        sys.exit(1)

    login_window = LoginWindow(db_manager)
    login_window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
