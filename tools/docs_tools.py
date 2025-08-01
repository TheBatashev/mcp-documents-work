"""
Инструменты для работы с DOCX файлами
"""

from typing import Dict, Any, List, Optional
from .utils import normalize_path, get_file_metadata

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

def get_docx_structure(file_path: str) -> Dict[str, Any]:
    """Получение структуры DOCX документа"""
    if not DOCX_AVAILABLE:
        return {"error": "python-docx не установлен. Установите: pip install python-docx"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        doc = Document(path)
        
        # Анализируем структуру документа
        paragraphs_info = []
        tables_info = []
        
        for i, paragraph in enumerate(doc.paragraphs):
            if paragraph.text.strip():
                # Определяем уровень заголовка
                style_name = paragraph.style.name
                is_heading = 'Heading' in style_name or 'Title' in style_name
                
                paragraphs_info.append({
                    "index": i,
                    "style": style_name,
                    "is_heading": is_heading,
                    "text_preview": paragraph.text[:100],
                    "text_length": len(paragraph.text)
                })
        
        # Информация о таблицах
        for i, table in enumerate(doc.tables):
            tables_info.append({
                "index": i,
                "rows": len(table.rows),
                "columns": len(table.columns) if table.rows else 0
            })
        
        return {
            "total_paragraphs": len(doc.paragraphs),
            "total_tables": len(doc.tables),
            "paragraphs": paragraphs_info,
            "tables": tables_info,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def extract_docx_text(file_path: str, include_tables: bool = True) -> Dict[str, Any]:
    """Извлечение текста из DOCX документа"""
    if not DOCX_AVAILABLE:
        return {"error": "python-docx не установлен. Установите: pip install python-docx"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        doc = Document(path)
        
        # Извлекаем текст из параграфов
        paragraphs_text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                paragraphs_text.append({
                    "style": paragraph.style.name,
                    "text": paragraph.text
                })
        
        # Извлекаем текст из таблиц
        tables_text = []
        if include_tables:
            for table_idx, table in enumerate(doc.tables):
                table_data = []
                for row in table.rows:
                    row_data = [cell.text for cell in row.cells]
                    table_data.append(row_data)
                
                tables_text.append({
                    "table_index": table_idx,
                    "data": table_data
                })
        
        # Полный текст документа
        full_text = '\n'.join([p.text for p in doc.paragraphs])
        
        return {
            "full_text": full_text,
            "paragraphs": paragraphs_text,
            "tables": tables_text if include_tables else [],
            "total_characters": len(full_text),
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}

def search_docx_content(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск в DOCX документе"""
    if not DOCX_AVAILABLE:
        return {"error": "python-docx не установлен. Установите: pip install python-docx"}
    
    try:
        path = normalize_path(file_path)
        if not path.exists():
            return {"error": "Файл не найден"}
        
        doc = Document(path)
        matches = []
        
        # Поиск в параграфах
        for para_idx, paragraph in enumerate(doc.paragraphs):
            text = paragraph.text
            search_text = text if case_sensitive else text.lower()
            search_term_processed = search_term if case_sensitive else search_term.lower()
            
            if search_term_processed in search_text:
                matches.append({
                    "type": "paragraph",
                    "index": para_idx,
                    "style": paragraph.style.name,
                    "content": text,
                    "position": search_text.find(search_term_processed)
                })
        
        # Поиск в таблицах
        for table_idx, table in enumerate(doc.tables):
            for row_idx, row in enumerate(table.rows):
                for cell_idx, cell in enumerate(row.cells):
                    text = cell.text
                    search_text = text if case_sensitive else text.lower()
                    search_term_processed = search_term if case_sensitive else search_term.lower()
                    
                    if search_term_processed in search_text:
                        matches.append({
                            "type": "table_cell",
                            "table_index": table_idx,
                            "row_index": row_idx,
                            "cell_index": cell_idx,
                            "content": text,
                            "position": search_text.find(search_term_processed)
                        })
        
        return {
            "search_term": search_term,
            "matches_found": len(matches),
            "matches": matches,
            "metadata": get_file_metadata(file_path)
        }
    except Exception as e:
        return {"error": str(e)}