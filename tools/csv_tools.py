"""
Инструменты для работы с CSV файлами
"""

import csv
from typing import Dict, Any, List, Optional
from .utils import normalize_path, get_file_metadata

def read_csv_file(file_path: str, delimiter: str = ',', encoding: str = 'utf-8') -> Dict[str, Any]:
    """Чтение CSV файла"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding=encoding, newline='') as f:
            # Определяем диалект CSV
            sample = f.read(1024)
            f.seek(0)
            sniffer = csv.Sniffer()
            dialect = sniffer.sniff(sample, delimiters=delimiter)
            
            reader = csv.DictReader(f, dialect=dialect)
            rows = list(reader)
            
        return {
            "headers": reader.fieldnames,
            "row_count": len(rows),
            "data": rows,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def get_csv_columns(file_path: str, columns: List[str], delimiter: str = ',') -> Dict[str, Any]:
    """Получение определенных столбцов из CSV"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            
            # Проверяем существование столбцов
            available_columns = reader.fieldnames
            missing_columns = [col for col in columns if col not in available_columns]
            
            if missing_columns:
                return {"error": f"Столбцы не найдены: {missing_columns}"}
            
            selected_data = []
            for row in reader:
                selected_row = {col: row[col] for col in columns}
                selected_data.append(selected_row)
        
        return {
            "selected_columns": columns,
            "available_columns": available_columns,
            "row_count": len(selected_data),
            "data": selected_data
        }
    except Exception as e:
        return {"error": str(e)}

def get_csv_rows(file_path: str, start_row: int = 1, end_row: Optional[int] = None, delimiter: str = ',') -> Dict[str, Any]:
    """Получение определенных строк из CSV"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            all_rows = list(reader)
            
        total_rows = len(all_rows)
        start_idx = max(0, start_row - 1)
        end_idx = min(total_rows, end_row) if end_row else total_rows
        
        selected_rows = all_rows[start_idx:end_idx]
        
        return {
            "headers": reader.fieldnames,
            "total_rows": total_rows,
            "selected_range": f"{start_row}-{end_idx}",
            "selected_rows": selected_rows,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def search_csv_content(file_path: str, search_term: str, column: Optional[str] = None, delimiter: str = ',') -> Dict[str, Any]:
    """Поиск в CSV файле"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            matches = []
            
            for row_num, row in enumerate(reader, 1):
                if column:
                    # Поиск в определенном столбце
                    if column in row and search_term.lower() in str(row[column]).lower():
                        matches.append({
                            "row_number": row_num,
                            "matched_column": column,
                            "matched_value": row[column],
                            "full_row": row
                        })
                else:
                    # Поиск во всех столбцах
                    for col, value in row.items():
                        if search_term.lower() in str(value).lower():
                            matches.append({
                                "row_number": row_num,
                                "matched_column": col,
                                "matched_value": value,
                                "full_row": row
                            })
                            break
        
        return {
            "search_term": search_term,
            "search_column": column or "all",
            "matches_found": len(matches),
            "matches": matches
        }
    except Exception as e:
        return {"error": str(e)}