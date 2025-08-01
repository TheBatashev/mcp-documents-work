"""
Инструменты для работы с TXT файлами
"""

from typing import Dict, Any, Optional
from .utils import normalize_path, get_file_metadata

def read_txt_file(file_path: str, start_line: int = 1, end_line: Optional[int] = None) -> Dict[str, Any]:
    """Чтение TXT файла по строкам с диапазоном"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        total_lines = len(lines)
        start_idx = max(0, start_line - 1)
        end_idx = min(total_lines, end_line) if end_line else total_lines
        
        selected_lines = lines[start_idx:end_idx]
        
        return {
            "total_lines": total_lines,
            "selected_range": f"{start_line}-{end_idx}",
            "content": selected_lines,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def search_in_txt(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск текста в TXT файле"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        matches = []
        search_func = str.find if case_sensitive else lambda s, term: s.lower().find(term.lower())
        
        for i, line in enumerate(lines, 1):
            if search_func(line, search_term) != -1:
                matches.append({
                    "line_number": i,
                    "content": line.strip(),
                    "position": search_func(line, search_term)
                })
        
        return {
            "search_term": search_term,
            "matches_found": len(matches),
            "matches": matches,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}