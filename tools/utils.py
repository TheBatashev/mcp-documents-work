"""
Общие утилиты для работы с файлами
"""

import os
from pathlib import Path
from typing import Dict, Any

def normalize_path(file_path: str) -> Path:
    """Нормализация пути к файлу"""
    return Path(file_path).resolve()

def get_file_metadata(file_path: str) -> Dict[str, Any]:
    """Получение метаданных файла"""
    path = normalize_path(file_path)
    if not path.exists():
        return {"error": "Файл не найден"}
    
    stat = path.stat()
    return {
        "name": path.name,
        "size": stat.st_size,
        "modified": stat.st_mtime,
        "extension": path.suffix,
        "absolute_path": str(path)
    }

def check_file_exists(file_path: str) -> bool:
    """Проверка существования файла"""
    return normalize_path(file_path).exists()