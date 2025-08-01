"""
Инструменты для работы с PDF файлами
"""

from typing import Dict, Any, List, Optional
from .utils import normalize_path, get_file_metadata

try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

def get_pdf_pages_info(file_path: str) -> Dict[str, Any]:
    """Получение информации о страницах PDF"""
    if not PDF_AVAILABLE:
        return {"error": "PyPDF2 не установлен. Установите: pip install PyPDF2"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            
            pages_info = []
            for i, page in enumerate(reader.pages):
                # Извлекаем текст для определения названия страницы
                text = page.extract_text()
                first_line = text.split('\n')[0][:100] if text else f"Страница {i+1}"
                
                pages_info.append({
                    "page_number": i + 1,
                    "title": first_line.strip(),
                    "text_length": len(text)
                })
        
        return {
            "total_pages": len(reader.pages),
            "pages": pages_info,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def extract_pdf_text(file_path: str, page_numbers: Optional[List[int]] = None) -> Dict[str, Any]:
    """Извлечение текста из PDF по страницам"""
    if not PDF_AVAILABLE:
        return {"error": "PyPDF2 не установлен. Установите: pip install PyPDF2"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            total_pages = len(reader.pages)
            
            # Если страницы не указаны, извлекаем все
            if page_numbers is None:
                page_numbers = list(range(1, total_pages + 1))
            
            extracted_pages = []
            for page_num in page_numbers:
                if 1 <= page_num <= total_pages:
                    page = reader.pages[page_num - 1]
                    text = page.extract_text()
                    
                    extracted_pages.append({
                        "page_number": page_num,
                        "text": text,
                        "text_length": len(text)
                    })
                else:
                    extracted_pages.append({
                        "page_number": page_num,
                        "error": f"Страница {page_num} не существует"
                    })
        
        return {
            "total_pages": total_pages,
            "requested_pages": page_numbers,
            "extracted_pages": extracted_pages,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def search_pdf_text(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск текста в PDF"""
    if not PDF_AVAILABLE:
        return {"error": "PyPDF2 не установлен. Установите: pip install PyPDF2"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            matches = []
            
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                search_text = text if case_sensitive else text.lower()
                search_term_processed = search_term if case_sensitive else search_term.lower()
                
                if search_term_processed in search_text:
                    # Находим все вхождения на странице
                    lines = text.split('\n')
                    for line_num, line in enumerate(lines):
                        line_search = line if case_sensitive else line.lower()
                        if search_term_processed in line_search:
                            matches.append({
                                "page_number": i + 1,
                                "line_number": line_num + 1,
                                "content": line.strip(),
                                "position": line_search.find(search_term_processed)
                            })
        
        return {
            "search_term": search_term,
            "matches_found": len(matches),
            "matches": matches,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}