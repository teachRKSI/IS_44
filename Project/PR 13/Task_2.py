import sys
from PySide6.QtSql import QSqlDatabase, QSqlQuery
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class NotesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Заметки через QSqlQuery")
        self.resize(360, 200)

        self.label = QLabel()
        self.label.setWordWrap(True)

        layout = QVBoxLayout(self)
        layout.addWidget(self.label)

        self.db = None
        self.init_and_load_notes()

    def init_and_load_notes(self):
        if "QSQLITE" not in QSqlDatabase.drivers():
            self.label.setText("Драйвер QSQLITE недоступен")
            return

        self.db = QSqlDatabase.addDatabase("QSQLITE", "notes_conn")
        self.db.setDatabaseName("notes.db")
        if not self.db.open():
            self.label.setText(self.db.lastError().text())
            return

        query = QSqlQuery(self.db)
        if not query.exec("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY,
                text TEXT NOT NULL
            )
        """):
            self.label.setText(query.lastError().text())
            return

        if not query.exec("SELECT COUNT(*) FROM notes"):
            self.label.setText(query.lastError().text())
            return

        if query.next() and query.value(0) == 0:
            initial_notes = [
                "Купить продукты",
                "Сдать практическую по PySide6",
                "Повторить SQL-запросы",
            ]
            query.prepare("INSERT INTO notes (text) VALUES (:text)")
            for note_text in initial_notes:
                query.bindValue(":text", note_text)
                if not query.exec():
                    self.label.setText(query.lastError().text())
                    return

        if not query.exec("SELECT id, text FROM notes ORDER BY id"):
            self.label.setText(query.lastError().text())
            return

        lines = []
        while query.next():
            note_id = query.value(0)
            note_text = query.value(1)
            lines.append(f"{note_id}. {note_text}")

        self.label.setText("\n".join(lines))

    def closeEvent(self, event):
        if self.db is not None:
            if self.db.isOpen():
                self.db.close()
            self.db = None
            QSqlDatabase.removeDatabase("notes_conn")
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NotesWindow()
    window.show()
    sys.exit(app.exec())