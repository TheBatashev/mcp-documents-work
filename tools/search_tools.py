"""
Универсальные инструменты поиска по содержимому файлов
"""

import os
from typing import Dict, Any, List
from .utils import normalize_path, get_file_metadata
from . import pdf_tools, csv_tools, txt_tools, xlsx_tools, docs_tools, json_tools

def search_in_file(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Универсальный поиск в файле по расширению"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        extension = path.suffix.lower()
        
        # Выбираем подходящий инструмент поиска
        if extension == '.pdf':
            return pdf_tools.search_pdf_text(file_path, search_term, case_sensitive)
        elif extension == '.csv':
            return csv_tools.search_csv_content(file_path, search_term)
        elif extension == '.txt':
            return txt_tools.search_in_txt(file_path, search_term, case_sensitive)
        elif extension in ['.xlsx', '.xls']:
            return xlsx_tools.search_xlsx_content(file_path, search_term)
        elif extension in ['.docx', '.doc']:
            return docs_tools.search_docx_content(file_path, search_term, case_sensitive)
        elif extension == '.json':
            return json_tools.search_json_keys(file_path, search_term)
        else:
            # Для неизвестных форматов пробуем как текстовый файл
            return txt_tools.search_in_txt(file_path, search_term, case_sensitive)
    
    except Exception as e:
        return {"error": str(e)}

def search_in_directory(directory_path: str, search_term: str, 
                       file_extensions: List[str] = None, 
                       case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск по всем файлам в директории"""
    try:
        dir_path = normalize_path(directory_path)
        if not dir_path.exists() or not dir_path.is_dir():
            return {"error": "Директория не найдена"}
        
        results = []
        supported_extensions = ['.pdf', '.csv', '.txt', '.xlsx', '.xls', '.docx', '.doc', '.json']
        
        # Если расширения не указаны, используем все поддерживаемые
        if file_extensions is None:
            file_extensions = supported_extensions
        
        for root, dirs, files in os.walk(dir_path):
            for file in files:
                file_path = os.path.join(root, file)
                file_ext = os.path.splitext(file)[1].lower()
                
                if file_ext in file_extensions:
                    search_result = search_in_file(file_path, search_term, case_sensitive)
                    
                    if 'matches_found' in search_result and search_result['matches_found'] > 0:
                        results.append({
                            "file_path": file_path,
                            "file_name": file,
                            "extension": file_ext,
                            "matches": search_result['matches_found'],
                            "search_result": search_result
                        })
        
        return {
            "directory": str(dir_path),
            "search_term": search_term,
            "searched_extensions": file_extensions,
            "files_with_matches": len(results),
            "total_matches": sum(r['matches'] for r in results),
            "results": results
        }
    
    except Exception as e:
        return {"error": str(e)}

def get_file_content_summary(file_path: str) -> Dict[str, Any]:
    """Получение краткой сводки содержимого файла"""
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        extension = path.suffix.lower()
        metadata = get_file_metadata(file_path)
        
        summary = {
            "file_info": metadata,
            "content_type": extension
        }
        
        # Получаем специфичную для формата информацию
        if extension == '.pdf':
            pdf_info = pdf_tools.get_pdf_pages_info(file_path)
            if 'error' not in pdf_info:
                summary['pages'] = pdf_info['total_pages']
                summary['structure'] = "PDF document"
        
        elif extension == '.csv':
            csv_info = csv_tools.read_csv_file(file_path)
            if 'error' not in csv_info:
                summary['rows'] = csv_info['row_count']
                summary['columns'] = len(csv_info['headers'])
                summary['headers'] = csv_info['headers']
        
        elif extension in ['.xlsx', '.xls']:
            xlsx_info = xlsx_tools.get_xlsx_sheets_info(file_path)
            if 'error' not in xlsx_info:
                summary['sheets'] = xlsx_info['total_sheets']
                summary['sheet_names'] = [s['name'] for s in xlsx_info['sheets']]
        
        elif extension in ['.docx', '.doc']:
            doc_info = docs_tools.get_docx_structure(file_path)
            if 'error' not in doc_info:
                summary['paragraphs'] = doc_info['total_paragraphs']
                summary['tables'] = doc_info['total_tables']
        
        elif extension == '.json':
            json_info = json_tools.parse_json_file(file_path)
            if 'error' not in json_info:
                summary['structure'] = json_info['structure']['type']
                if json_info['structure']['type'] == 'object':
                    summary['keys'] = json_info['structure']['key_count']
        
        elif extension == '.txt':
            txt_info = txt_tools.read_txt_file(file_path)
            if 'error' not in txt_info:
                summary['lines'] = txt_info['total_lines']
        
        return summary
    
    except Exception as e:
        return {"error": str(e)}