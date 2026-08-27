#!/usr/bin/env python3
"""
Convierte la Carta de Presentación de Markdown a PDF
"""

import markdown
from weasyprint import HTML, CSS
from pathlib import Path

def convert_carta_to_pdf():
    # Leer el archivo markdown
    carta_path = Path("/workspace/CARTA_PRESENTACION.md")
    with open(carta_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convertir markdown a HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['extra', 'codehilite', 'tables']
    )
    
    # CSS profesional para la carta
    css = """
    @page {
        size: A4;
        margin: 2.5cm;
    }
    
    body {
        font-family: 'Arial', 'Helvetica', sans-serif;
        font-size: 11pt;
        line-height: 1.6;
        color: #333;
    }
    
    h1 {
        font-size: 20pt;
        color: #2c3e50;
        margin-bottom: 5px;
        border-bottom: 2px solid #3498db;
        padding-bottom: 8px;
    }
    
    h2 {
        font-size: 14pt;
        color: #2c3e50;
        margin-top: 18px;
        margin-bottom: 10px;
        border-bottom: 1px solid #e0e0e0;
        padding-bottom: 4px;
    }
    
    h3 {
        font-size: 12pt;
        color: #34495e;
        margin-top: 12px;
        margin-bottom: 6px;
    }
    
    p {
        margin-bottom: 10px;
        text-align: justify;
    }
    
    ul {
        margin: 10px 0;
        padding-left: 25px;
    }
    
    li {
        margin-bottom: 5px;
    }
    
    strong, b {
        color: #2c3e50;
        font-weight: bold;
    }
    
    hr {
        border: none;
        border-top: 1px solid #e0e0e0;
        margin: 20px 0;
    }
    
    blockquote {
        border-left: 4px solid #3498db;
        padding-left: 15px;
        margin: 15px 0;
        color: #555;
        font-style: italic;
    }
    
    a {
        color: #3498db;
        text-decoration: none;
    }
    
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
    }
    
    th, td {
        padding: 10px;
        text-align: left;
        border-bottom: 1px solid #e0e0e0;
    }
    
    th {
        background-color: #f8f9fa;
        font-weight: bold;
        color: #2c3e50;
    }
    
    /* Evitar saltos de página en párrafos */
    p {
        page-break-inside: avoid;
    }
    
    h1, h2, h3 {
        page-break-after: avoid;
    }
    """
    
    # Construir HTML completo
    full_html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Carta de Presentación - Nicolás Viruel</title>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Generar PDF
    output_path = "/workspace/CARTA_PRESENTACION.pdf"
    HTML(string=full_html).write_pdf(
        output_path,
        stylesheets=[CSS(string=css)]
    )
    
    print(f"✅ PDF generado exitosamente: {output_path}")
    return output_path

if __name__ == "__main__":
    convert_carta_to_pdf()
