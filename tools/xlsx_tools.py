"""
Инструменты для работы с XLSX файлами
"""

from typing import Dict, Any, List, Optional
from .utils import normalize_path, get_file_metadata

try:
    import openpyxl
    XLSX_AVAILABLE = True
except ImportError:
    XLSX_AVAILABLE = False

def get_xlsx_sheets_info(file_path: str) -> Dict[str, Any]:
    """Получение информации о листах XLSX файла"""
    if not XLSX_AVAILABLE:
        return {"error": "openpyxl не установлен. Установите: pip install openpyxl"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        workbook = openpyxl.load_workbook(path, read_only=True)
        
        sheets_info = []
        for sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]
            
            # Получаем размеры листа
            max_row = sheet.max_row
            max_col = sheet.max_column
            
            sheets_info.append({
                "name": sheet_name,
                "max_row": max_row,
                "max_column": max_col,
                "dimensions": f"{max_row}x{max_col}"
            })
        
        workbook.close()
        
        return {
            "total_sheets": len(workbook.sheetnames),
            "sheets": sheets_info,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def read_xlsx_sheet(file_path: str, sheet_name: Optional[str] = None, 
                   start_row: int = 1, end_row: Optional[int] = None,
                   start_col: int = 1, end_col: Optional[int] = None) -> Dict[str, Any]:
    """Чтение данных из листа XLSX"""
    if not XLSX_AVAILABLE:
        return {"error": "openpyxl не установлен. Установите: pip install openpyxl"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        workbook = openpyxl.load_workbook(path, read_only=True)
        
        # Выбираем лист
        if sheet_name:
            if sheet_name not in workbook.sheetnames:
                return {"error": f"Лист '{sheet_name}' не найден"}
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.active
            sheet_name = sheet.title
        
        # Определяем диапазон
        max_row = sheet.max_row
        max_col = sheet.max_column
        
        end_row = min(max_row, end_row) if end_row else max_row
        end_col = min(max_col, end_col) if end_col else max_col
        
        # Читаем данные
        data = []
        for row in sheet.iter_rows(min_row=start_row, max_row=end_row,
                                  min_col=start_col, max_col=end_col,
                                  values_only=True):
            data.append(list(row))
        
        workbook.close()
        
        return {
            "sheet_name": sheet_name,
            "range": f"R{start_row}C{start_col}:R{end_row}C{end_col}",
            "rows_count": len(data),
            "columns_count": len(data[0]) if data else 0,
            "data": data,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def get_xlsx_cell_value(file_path: str, sheet_name: Optional[str] = None, 
                       cell_address: str = "A1") -> Dict[str, Any]:
    """Получение значения конкретной ячейки"""
    if not XLSX_AVAILABLE:
        return {"error": "openpyxl не установлен. Установите: pip install openpyxl"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        workbook = openpyxl.load_workbook(path, read_only=True)
        
        # Выбираем лист
        if sheet_name:
            if sheet_name not in workbook.sheetnames:
                return {"error": f"Лист '{sheet_name}' не найден"}
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.active
            sheet_name = sheet.title
        
        # Получаем значение ячейки
        cell = sheet[cell_address]
        value = cell.value
        
        workbook.close()
        
        return {
            "sheet_name": sheet_name,
            "cell_address": cell_address,
            "value": value,
            "value_type": type(value).__name__ if value is not None else "None"
        }
    except Exception as e:
        return {"error": str(e)}

def search_xlsx_content(file_path: str, search_term: str, 
                       sheet_name: Optional[str] = None) -> Dict[str, Any]:
    """Поиск в XLSX файле"""
    if not XLSX_AVAILABLE:
        return {"error": "openpyxl не установлен. Установите: pip install openpyxl"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        workbook = openpyxl.load_workbook(path, read_only=True)
        matches = []
        
        sheets_to_search = [sheet_name] if sheet_name else workbook.sheetnames
        
        for current_sheet_name in sheets_to_search:
            if current_sheet_name not in workbook.sheetnames:
                continue
                
            sheet = workbook[current_sheet_name]
            
            for row in sheet.iter_rows(values_only=True):
                for col_idx, cell_value in enumerate(row, 1):
                    if cell_value and search_term.lower() in str(cell_value).lower():
                        matches.append({
                            "sheet_name": current_sheet_name,
                            "row": sheet.max_row - len(list(sheet.iter_rows())) + 1,
                            "column": col_idx,
                            "cell_address": f"{openpyxl.utils.get_column_letter(col_idx)}{len(matches) + 1}",
                            "value": cell_value
                        })
        
        workbook.close()
        
        return {
            "search_term": search_term,
            "searched_sheets": sheets_to_search,
            "matches_found": len(matches),
            "matches": matches
        }
    except Exception as e:
        return {"error": str(e)}