import csv
import os
from PySide6.QtSql import QSqlDatabase, QSqlQuery
from PySide6.QtWidgets import QMessageBox


class DatabaseManager:
    def __init__(self, db_path: str = "shop.db", data_dir: str = "data"):
        self.db_path = db_path
        self.data_dir = data_dir
        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName(self.db_path)

    def connect(self) -> bool:
        if not self.db.open():
            QMessageBox.critical(
                None,
                "Ошибка базы данных",
                f"Не удалось открыть базу данных:\n{self.db.lastError().text()}",
            )
            return False

        # Включаем поддержку внешних ключей в SQLite
        query = QSqlQuery(self.db)
        if not query.exec("PRAGMA foreign_keys = ON;"):
            QMessageBox.critical(
                None,
                "Ошибка базы данных",
                f"Не удалось включить внешние ключи:\n{query.lastError().text()}",
            )
            return False
        return True

    def init_database(self) -> bool:
        if not self.create_tables():
            return False
        return self.import_all_csv()

    def create_tables(self) -> bool:
        ddl_statements = [
            """
            CREATE TABLE IF NOT EXISTS roles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                login TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                full_name TEXT NOT NULL,
                role_id INTEGER NOT NULL,
                FOREIGN KEY (role_id) REFERENCES roles(id)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category_id INTEGER NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL,
                discount REAL NOT NULL DEFAULT 0,
                image_path TEXT DEFAULT '',
                FOREIGN KEY (category_id) REFERENCES categories(id)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                status TEXT NOT NULL,
                address TEXT NOT NULL,
                order_date TEXT DEFAULT '',
                product_id INTEGER DEFAULT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (product_id) REFERENCES products(id)
            );
            """,
        ]

        query = QSqlQuery(self.db)
        for sql in ddl_statements:
            if not query.exec(sql):
                QMessageBox.critical(
                    None,
                    "Ошибка создания таблиц",
                    f"Ошибка SQL:\n{query.lastError().text()}",
                )
                return False

        if os.path.exists(os.path.join(self.data_dir, "order_items.csv")):
            ok = query.exec(
                """
                CREATE TABLE IF NOT EXISTS order_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL DEFAULT 1,
                    FOREIGN KEY (order_id) REFERENCES orders(id),
                    FOREIGN KEY (product_id) REFERENCES products(id)
                );
                """
            )
            if not ok:
                QMessageBox.critical(
                    None,
                    "Ошибка создания таблиц",
                    f"Ошибка SQL:\n{query.lastError().text()}",
                )
                return False

        return True

    def _table_is_empty(self, table_name: str) -> bool:
        query = QSqlQuery(self.db)
        if not query.exec(f"SELECT COUNT(*) FROM {table_name};"):
            QMessageBox.critical(
                None,
                "Ошибка чтения таблицы",
                f"Ошибка проверки таблицы {table_name}:\n{query.lastError().text()}",
            )
            return False
        if query.next():
            return int(query.value(0)) == 0
        return True

    def _read_csv_rows(self, filename: str):
        filepath = os.path.join(self.data_dir, filename)
        if not os.path.exists(filepath):
            return None, []

        raw_text = None
        for encoding in ("utf-8-sig", "cp1251"):
            try:
                with open(filepath, "r", encoding=encoding, newline="") as f:
                    raw_text = f.read()
                break
            except UnicodeDecodeError:
                continue

        if raw_text is None:
            QMessageBox.warning(
                None, "Ошибка кодировки", f"Не удалось прочитать файл {filepath}."
            )
            return None, []

        lines = [line for line in raw_text.splitlines() if line.strip()]
        if not lines:
            return None, []

        delimiter = ";" if lines[0].count(";") >= lines[0].count(",") and ";" in lines[0] else ","
        reader = csv.reader(lines, delimiter=delimiter)
        headers = [h.strip().lower() for h in next(reader)]
        rows = [[cell.strip() for cell in row] for row in reader if any(c.strip() for c in row)]
        return headers, rows

    def import_all_csv(self) -> bool:
        tables_order = ["roles", "users", "categories", "products", "orders"]
        if os.path.exists(os.path.join(self.data_dir, "order_items.csv")):
            tables_order.append("order_items")

        for table in tables_order:
            if not self._table_is_empty(table):
                continue

            headers, rows = self._read_csv_rows(f"{table}.csv")
            if not headers or not rows:
                continue

            if not self._insert_csv_rows(table, headers, rows):
                return False

        return True

    def _insert_csv_rows(self, table: str, headers: list, rows: list) -> bool:
        allowed_columns = {
            "roles": {"id", "name"},
            "users": {"id", "login", "password", "full_name", "role_id"},
            "categories": {"id", "name"},
            "products": {"id", "title", "category_id", "price", "stock", "discount", "image_path"},
            "orders": {"id", "user_id", "status", "address", "order_date", "product_id"},
            "order_items": {"id", "order_id", "product_id", "quantity"},
        }

        valid_indices = [i for i, col in enumerate(headers) if col in allowed_columns[table]]
        cols = [headers[i] for i in valid_indices]
        placeholders = [f":{col}" for col in cols]

        sql = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(placeholders)});"
        query = QSqlQuery(self.db)

        self.db.transaction()
        for row in rows:
            query.prepare(sql)
            for idx, col in zip(valid_indices, cols):
                val = row[idx] if idx < len(row) else ""
                typed_val = self._convert_value(col, val)
                query.bindValue(f":{col}", typed_val)

            if not query.exec():
                self.db.rollback()
                QMessageBox.critical(
                    None,
                    "Ошибка импорта CSV",
                    f"Таблица '{table}':\n{query.lastError().text()}",
                )
                return False

        self.db.commit()
        return True

    @staticmethod
    def _convert_value(col: str, val: str):
        if col in ("id", "role_id", "category_id", "stock", "user_id", "order_id", "product_id", "quantity"):
            if val == "" or val.lower() == "null":
                return None
            return int(val)
        if col in ("price", "discount"):
            if val == "":
                return 0.0
            return float(val.replace(",", "."))
        return val
