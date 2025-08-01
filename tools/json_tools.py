"""
Инструменты для работы с JSON файлами
"""

import json
from typing import Dict, Any, List
from .utils import normalize_path, get_file_metadata

def parse_json_file(file_path: str) -> Dict[str, Any]:
    """Парсинг JSON файла и анализ структуры"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        def analyze_structure(obj, path="root"):
            """Анализ структуры JSON"""
            if isinstance(obj, dict):
                return {
                    "type": "object",
                    "keys": list(obj.keys()),
                    "key_count": len(obj),
                    "children": {k: analyze_structure(v, f"{path}.{k}") for k, v in obj.items()}
                }
            elif isinstance(obj, list):
                return {
                    "type": "array",
                    "length": len(obj),
                    "item_types": list(set(type(item).__name__ for item in obj))
                }
            else:
                return {
                    "type": type(obj).__name__,
                    "value": obj if len(str(obj)) < 100 else str(obj)[:100] + "..."
                }
        
        return {
            "data": data,
            "structure": analyze_structure(data),
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def get_json_value(file_path: str, json_path: str) -> Dict[str, Any]:
    """Получение значения по JSON пути (например: 'users.0.name')"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Парсинг пути
        keys = json_path.split('.')
        current = data
        
        for key in keys:
            if key.isdigit() and isinstance(current, list):
                current = current[int(key)]
            elif isinstance(current, dict):
                current = current[key]
            else:
                return {"error": f"Невозможно получить значение по пути: {json_path}"}
        
        return {
            "path": json_path,
            "value": current,
            "type": type(current).__name__
        }
    except Exception as e:
        return {"error": str(e)}

def search_json_keys(file_path: str, search_term: str) -> Dict[str, Any]:
    """Поиск ключей в JSON файле"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        found_keys = []
        
        def search_recursive(obj, current_path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    full_path = f"{current_path}.{key}" if current_path else key
                    if search_term.lower() in key.lower():
                        found_keys.append({
                            "key": key,
                            "path": full_path,
                            "value_type": type(value).__name__
                        })
                    search_recursive(value, full_path)
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    search_recursive(item, f"{current_path}[{i}]")
        
        search_recursive(data)
        
        return {
            "search_term": search_term,
            "found_keys": found_keys,
            "total_matches": len(found_keys)
        }
    except Exception as e:
        return {"error": str(e)}