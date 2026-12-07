import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from PySide6.QtSql import QSqlDatabase, QSqlQuery

def init_db(db: QSqlDatabase) -> str:
    query = QSqlQuery(db)

    if not query.exec("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY,
            text TEXT NOT NULL
        )
    """):
        return f"ошибка создания таблицы: {query.lastError().text()}"

    if not query.exec("SELECT COUNT(*) FROM notes"):
        return f"Ошибка чтения: {query.lastError().text()}"
    query.next()
    if query.value(0) > 0:
        return ""

    notes = ["скачать обои клещ раяль", "когда объяснил лор проекта гештальт", "продам гараж ; DROP TABLE notes"]
    for note in notes:
        query.prepare("INSERT INTO notes (text) VALUES (:text)")
        query.bindValue(":text", note)
        if not query.exec():
            return f"Ошибка вставки: {query.lastError().text()}"

    return ""


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notes")
        self.resize(400, 250)

        layout = QVBoxLayout(self)
        self.label = QLabel()
        self.label.setWordWrap(True)
        layout.addWidget(self.label)

        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName("notes.db")

        if not self.db.open():
            self.label.setText(f"ошибка подключения: {self.db.lastError().text()}")
            return

        err = init_db(self.db)
        if err:
            self.label.setText(err)
            return

        self.label.setText(self.read_notes())

    def read_notes(self) -> str:
        query = QSqlQuery(self.db)
        if not query.exec("SELECT id, text FROM notes"):
            return f"Ошибка чтения: {query.lastError().text()}"

        lines = []
        while query.next():
            lines.append(f"{query.value(0)}. {query.value(1)}")
        return "\n".join(lines)

    def closeEvent(self, event):
        if self.db is not None and self.db.isOpen():
            self.db.close()
        super().closeEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
