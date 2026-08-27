#!/usr/bin/env python3
"""
Convierte el CV de Markdown a PDF con formato profesional
"""

import markdown
from weasyprint import HTML, CSS
from pathlib import Path

def convert_cv_to_pdf():
    # Leer el archivo markdown
    cv_path = Path("/workspace/CV_NicolasViruel_Optimizado.md")
    with open(cv_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convertir markdown a HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['extra', 'codehilite', 'tables']
    )
    
    # CSS profesional para el CV
    css = """
    @page {
        size: A4;
        margin: 2cm 1.5cm;
    }
    
    body {
        font-family: 'Arial', 'Helvetica', sans-serif;
        font-size: 10pt;
        line-height: 1.4;
        color: #333;
    }
    
    h1 {
        font-size: 24pt;
        color: #2c3e50;
        margin-bottom: 5px;
        border-bottom: 3px solid #3498db;
        padding-bottom: 10px;
    }
    
    h2 {
        font-size: 16pt;
        color: #2c3e50;
        margin-top: 20px;
        margin-bottom: 10px;
        border-bottom: 2px solid #e0e0e0;
        padding-bottom: 5px;
    }
    
    h3 {
        font-size: 13pt;
        color: #34495e;
        margin-top: 15px;
        margin-bottom: 8px;
    }
    
    h4 {
        font-size: 11pt;
        color: #7f8c8d;
        margin-top: 10px;
        margin-bottom: 5px;
    }
    
    p {
        margin-bottom: 8px;
        text-align: justify;
    }
    
    ul {
        margin: 8px 0;
        padding-left: 20px;
    }
    
    li {
        margin-bottom: 4px;
    }
    
    strong, b {
        color: #2c3e50;
        font-weight: bold;
    }
    
    em {
        color: #555;
    }
    
    hr {
        border: none;
        border-top: 1px solid #e0e0e0;
        margin: 15px 0;
    }
    
    code {
        background-color: #f4f4f4;
        padding: 2px 4px;
        border-radius: 3px;
        font-family: 'Courier New', monospace;
        font-size: 9pt;
    }
    
    pre {
        background-color: #f4f4f4;
        padding: 10px;
        border-radius: 5px;
        border-left: 4px solid #3498db;
        overflow-x: auto;
        font-size: 9pt;
    }
    
    a {
        color: #3498db;
        text-decoration: none;
    }
    
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 10px 0;
    }
    
    th, td {
        padding: 8px;
        text-align: left;
        border-bottom: 1px solid #e0e0e0;
    }
    
    th {
        background-color: #f8f9fa;
        font-weight: bold;
        color: #2c3e50;
    }
    
    /* Evitar saltos de página en secciones críticas */
    h2, h3 {
        page-break-after: avoid;
    }
    
    ul, ol {
        page-break-inside: avoid;
    }
    """
    
    # Construir HTML completo
    full_html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>CV - Nicolás Viruel</title>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Generar PDF
    output_path = "/workspace/CV_NicolasViruel_Optimizado.pdf"
    HTML(string=full_html).write_pdf(
        output_path,
        stylesheets=[CSS(string=css)]
    )
    
    print(f"✅ PDF generado exitosamente: {output_path}")
    return output_path

if __name__ == "__main__":
    convert_cv_to_pdf()
