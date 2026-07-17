"""
Общие пути проекта SmartChild Product.
"""

from pathlib import Path

# Корень проекта
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

# backend/
BACKEND_DIR = ROOT_DIR / "backend"

# config/
CONFIG_DIR = BACKEND_DIR / "config"

# Хранилище
STORAGE_DIR = ROOT_DIR / "storage"

# Документация
DOCS_DIR = ROOT_DIR / "docs"

# Статические файлы исходников
STATIC_DIR = BACKEND_DIR / "static"

# Пользовательские шаблоны
TEMPLATES_DIR = BACKEND_DIR / "templates"

# Медиафайлы
MEDIA_DIR = STORAGE_DIR / "media"

# Собранная статика
STATIC_ROOT_DIR = STORAGE_DIR / "static"
