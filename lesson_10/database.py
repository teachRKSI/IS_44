import csv
from pathlib import Path
from PySide6.QtSql import QSqlDatabase, QSqlQuery
from PySide6.QtWidgets import QMessageBox


class Database:
    def __init__(self):
        self.folder = Path(__file__).resolve().parent
        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName(str(self.folder / "shop.db"))

    def query(self, sql, **values):
        query = QSqlQuery(self.db)
        if query.prepare(sql):
            for key, value in values.items():
                query.bindValue(":" + key, value)
            if query.exec():
                return query
        QMessageBox.critical(None, "Ошибка базы данных", query.lastError().text())
        return None

    def rows(self, sql, **values):
        query = self.query(sql, **values)
        result = []
        if query is not None:
            while query.next():
                result.append([query.value(i) for i in range(query.record().count())])
        return result

    def open(self):
        if not self.db.open():
            QMessageBox.critical(None, "Ошибка подключения", self.db.lastError().text())
            return False
        if self.query("PRAGMA foreign_keys = ON") is None:
            return False
        if "orders" in self.db.tables():
            return True

        tables = {
            "roles": "id INTEGER PRIMARY KEY, name TEXT NOT NULL",
            "users": """id INTEGER PRIMARY KEY, login TEXT UNIQUE, password TEXT,
                        full_name TEXT, role_id INTEGER REFERENCES roles(id)""",
            "categories": "id INTEGER PRIMARY KEY, name TEXT NOT NULL",
            "products": """id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                           category_id INTEGER REFERENCES categories(id),
                           price REAL, stock INTEGER, discount REAL, image_path TEXT""",
            "orders": """id INTEGER PRIMARY KEY, user_id INTEGER REFERENCES users(id),
                         status TEXT, address TEXT, product_id INTEGER REFERENCES products(id),
                         order_date TEXT"""
        }
        if not self.db.transaction():
            QMessageBox.critical(None, "Ошибка базы данных", self.db.lastError().text())
            return False
        try:
            for table, columns in tables.items():
                if self.query(f"CREATE TABLE {table} ({columns})") is None:
                    self.db.rollback()
                    return False
                path = self.folder / "data" / (table + ".csv")
                with path.open(encoding="utf-8-sig", newline="") as file:
                    for row in csv.DictReader(file):
                        fields = ", ".join(row)
                        params = ", ".join(":" + key for key in row)
                        sql = f"INSERT INTO {table} ({fields}) VALUES ({params})"
                        if self.query(sql, **row) is None:
                            self.db.rollback()
                            return False
        except (OSError, ValueError, csv.Error) as error:
            self.db.rollback()
            QMessageBox.critical(None, "Ошибка чтения CSV", str(error))
            return False
        if not self.db.commit():
            QMessageBox.critical(None, "Ошибка сохранения", self.db.lastError().text())
            self.db.rollback()
            return False
        return True
