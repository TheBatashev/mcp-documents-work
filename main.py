#!/usr/bin/env python3
"""
MCP сервер для работы с документами различных форматов
Поддерживает PDF, CSV, TXT, XLSX, JSON, DOCS
"""

from typing import Dict, Any, Optional, List
from fastmcp import FastMCP

# Импортируем все инструменты
from tools.utils import get_file_metadata
from tools import pdf_tools, csv_tools, txt_tools, xlsx_tools, json_tools, docs_tools, search_tools

# Создаем MCP сервер
mcp = FastMCP("Document Tools")

# === ОБЩИЕ ИНСТРУМЕНТЫ ===
@mcp.tool()
def get_file_info(file_path: str) -> Dict[str, Any]:
    """Получение метаданных файла"""
    return get_file_metadata(file_path)

@mcp.tool()
def get_file_summary(file_path: str) -> Dict[str, Any]:
    """Получение краткой сводки содержимого файла"""
    return search_tools.get_file_content_summary(file_path)

# === PDF ИНСТРУМЕНТЫ ===
@mcp.tool()
def get_pdf_pages_info(file_path: str) -> Dict[str, Any]:
    """Получение списка страниц PDF с их названиями"""
    return pdf_tools.get_pdf_pages_info(file_path)

@mcp.tool()
def extract_pdf_text(file_path: str, page_numbers: Optional[List[int]] = None) -> Dict[str, Any]:
    """Извлечение текста из PDF по страницам"""
    return pdf_tools.extract_pdf_text(file_path, page_numbers)

@mcp.tool()
def search_pdf_text(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск текста в PDF файле"""
    return pdf_tools.search_pdf_text(file_path, search_term, case_sensitive)

# === CSV ИНСТРУМЕНТЫ ===
@mcp.tool()
def read_csv_file(file_path: str, delimiter: str = ',', encoding: str = 'utf-8') -> Dict[str, Any]:
    """Чтение CSV файла"""
    return csv_tools.read_csv_file(file_path, delimiter, encoding)

@mcp.tool()
def get_csv_columns(file_path: str, columns: List[str], delimiter: str = ',') -> Dict[str, Any]:
    """Получение определенных столбцов из CSV"""
    return csv_tools.get_csv_columns(file_path, columns, delimiter)

@mcp.tool()
def get_csv_rows(file_path: str, start_row: int = 1, end_row: Optional[int] = None, delimiter: str = ',') -> Dict[str, Any]:
    """Получение определенных строк из CSV"""
    return csv_tools.get_csv_rows(file_path, start_row, end_row, delimiter)

@mcp.tool()
def search_csv_content(file_path: str, search_term: str, column: Optional[str] = None, delimiter: str = ',') -> Dict[str, Any]:
    """Поиск в CSV файле"""
    return csv_tools.search_csv_content(file_path, search_term, column, delimiter)

# === TXT ИНСТРУМЕНТЫ ===
@mcp.tool()
def read_txt_file(file_path: str, start_line: int = 1, end_line: Optional[int] = None) -> Dict[str, Any]:
    """Чтение TXT файла по строкам с диапазоном"""
    return txt_tools.read_txt_file(file_path, start_line, end_line)

@mcp.tool()
def search_txt_content(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск в TXT файле"""
    return txt_tools.search_in_txt(file_path, search_term, case_sensitive)

# === XLSX ИНСТРУМЕНТЫ ===
@mcp.tool()
def get_xlsx_sheets_info(file_path: str) -> Dict[str, Any]:
    """Получение информации о листах XLSX файла"""
    return xlsx_tools.get_xlsx_sheets_info(file_path)

@mcp.tool()
def read_xlsx_sheet(file_path: str, sheet_name: Optional[str] = None, 
                   start_row: int = 1, end_row: Optional[int] = None,
                   start_col: int = 1, end_col: Optional[int] = None) -> Dict[str, Any]:
    """Чтение данных из листа XLSX"""
    return xlsx_tools.read_xlsx_sheet(file_path, sheet_name, start_row, end_row, start_col, end_col)

@mcp.tool()
def get_xlsx_cell_value(file_path: str, sheet_name: Optional[str] = None, cell_address: str = "A1") -> Dict[str, Any]:
    """Получение значения конкретной ячейки XLSX"""
    return xlsx_tools.get_xlsx_cell_value(file_path, sheet_name, cell_address)

@mcp.tool()
def search_xlsx_content(file_path: str, search_term: str, sheet_name: Optional[str] = None) -> Dict[str, Any]:
    """Поиск в XLSX файле"""
    return xlsx_tools.search_xlsx_content(file_path, search_term, sheet_name)

# === JSON ИНСТРУМЕНТЫ ===
@mcp.tool()
def parse_json_file(file_path: str) -> Dict[str, Any]:
    """Парсинг JSON файла и анализ структуры"""
    return json_tools.parse_json_file(file_path)

@mcp.tool()
def get_json_value(file_path: str, json_path: str) -> Dict[str, Any]:
    """Получение значения по JSON пути"""
    return json_tools.get_json_value(file_path, json_path)

@mcp.tool()
def search_json_keys(file_path: str, search_term: str) -> Dict[str, Any]:
    """Поиск ключей в JSON файле"""
    return json_tools.search_json_keys(file_path, search_term)

# === DOCX ИНСТРУМЕНТЫ ===
@mcp.tool()
def get_docx_structure(file_path: str) -> Dict[str, Any]:
    """Получение структуры DOCX документа"""
    return docs_tools.get_docx_structure(file_path)

@mcp.tool()
def extract_docx_text(file_path: str, include_tables: bool = True) -> Dict[str, Any]:
    """Извлечение текста из DOCX документа"""
    return docs_tools.extract_docx_text(file_path, include_tables)

@mcp.tool()
def search_docx_content(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск в DOCX документе"""
    return docs_tools.search_docx_content(file_path, search_term, case_sensitive)

# === УНИВЕРСАЛЬНЫЕ ИНСТРУМЕНТЫ ПОИСКА ===
@mcp.tool()
def search_in_file(file_path: str, search_term: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """Универсальный поиск в файле (автоопределение формата)"""
    return search_tools.search_in_file(file_path, search_term, case_sensitive)

@mcp.tool()
def search_in_directory(directory_path: str, search_term: str, 
                       file_extensions: Optional[List[str]] = None, 
                       case_sensitive: bool = False) -> Dict[str, Any]:
    """Поиск по всем файлам в директории"""
    return search_tools.search_in_directory(directory_path, search_term, file_extensions, case_sensitive)

def main():
    """Точка входа для MCP сервера"""
    mcp.run()

if __name__ == "__main__":
    main()