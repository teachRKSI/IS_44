APP_QSS = """
QWidget {
    background-color: #F4F6F9;
    color: #1E293B;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QLabel#TitleLabel {
    font-size: 20px;
    font-weight: bold;
    color: #0F172A;
}

QLabel#UserLabel {
    font-weight: bold;
    color: #1D4ED8;
    padding: 4px 8px;
}

QPushButton {
    background-color: #2563EB;
    color: #FFFFFF;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #1D4ED8;
}

QPushButton:pressed {
    background-color: #1E40AF;
}

QPushButton#SecondaryButton {
    background-color: #64748B;
}

QPushButton#SecondaryButton:hover {
    background-color: #475569;
}

QPushButton#DangerButton {
    background-color: #DC2626;
}

QPushButton#DangerButton:hover {
    background-color: #B91C1C;
}

QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit {
    background-color: #FFFFFF;
    color: #1E293B;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 6px 10px;
    min-height: 22px;
}

QLineEdit:hover, QComboBox:hover, QSpinBox:hover, QDoubleSpinBox:hover, QDateEdit:hover {
    border: 1px solid #2563EB;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QDateEdit:focus {
    border: 2px solid #2563EB;
}

QLineEdit:read-only {
    background-color: #E2E8F0;
    color: #475569;
}

QTableWidget {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    gridline-color: #E2E8F0;
    selection-background-color: #DBEAFE;
    selection-color: #0F172A;
}

QHeaderView::section {
    background-color: #E2E8F0;
    color: #0F172A;
    font-weight: bold;
    padding: 8px;
    border: none;
    border-right: 1px solid #CBD5E1;
    border-bottom: 1px solid #CBD5E1;
}

QTabWidget::pane {
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    background-color: #FFFFFF;
}

QTabBar::tab {
    background-color: #E2E8F0;
    color: #334155;
    padding: 8px 18px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    margin-right: 4px;
    font-weight: 600;
}

QTabBar::tab:selected {
    background-color: #2563EB;
    color: #FFFFFF;
}

QTabBar::tab:hover:!selected {
    background-color: #CBD5E1;
}
"""
