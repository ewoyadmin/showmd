#!/usr/bin/env python3

import argparse
import sys
import os
import tempfile
import webbrowser
from pathlib import Path
import markdown


def parse_arguments():
    parser = argparse.ArgumentParser(description='Convert markdown file to HTML and display in default browser')
    parser.add_argument('markdown_file', help='Path to the markdown file to convert')
    parser.add_argument('--theme', choices=['light', 'dark'], default='light', 
                       help='Choose theme: light (default) or dark')
    return parser.parse_args()


def read_markdown_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")
    except PermissionError:
        raise PermissionError(f"Permission denied reading file: {file_path}")
    except Exception as e:
        raise Exception(f"Error reading file: {e}")


def convert_markdown_to_html(markdown_content, theme='light'):
    md = markdown.Markdown(extensions=['extra', 'codehilite', 'toc'])
    html_content = md.convert(markdown_content)
    
    # Choose color scheme based on theme
    if theme == 'dark':
        colors = {
            'bg': '#0d1117',
            'text': '#e6edf3',
            'header_border': '#21262d',
            'code_bg': '#161b22',
            'code_inline_bg': 'rgba(110,118,129,0.4)',
            'pre_bg': '#161b22',
            'pre_border': '#30363d',
            'blockquote_border': '#30363d',
            'blockquote_text': '#7d8590',
            'table_border': '#30363d',
            'table_header_bg': '#21262d',
            'link_color': '#58a6ff',
            'hr_color': '#21262d'
        }
    else:  # light theme
        colors = {
            'bg': '#ffffff',
            'text': '#24292e',
            'header_border': '#eaecef',
            'code_bg': 'rgba(27,31,35,.05)',
            'code_inline_bg': 'rgba(27,31,35,.05)',
            'pre_bg': '#f6f8fa',
            'pre_border': '#e1e4e8',
            'blockquote_border': '#dfe2e5',
            'blockquote_text': '#6a737d',
            'table_border': '#dfe2e5',
            'table_header_bg': '#f6f8fa',
            'link_color': '#0366d6',
            'hr_color': '#eaecef'
        }
    
    # Create complete HTML document with theme-based styling
    full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Markdown Preview</title>
    <style>
        body {{ 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; 
            line-height: 1.6; 
            max-width: 980px;
            margin: 0 auto;
            padding: 40px;
            color: {colors['text']};
            background-color: {colors['bg']};
        }}
        h1, h2, h3, h4, h5, h6 {{ 
            margin-top: 24px; 
            margin-bottom: 16px; 
            font-weight: 600; 
            line-height: 1.25; 
        }}
        h1 {{ 
            font-size: 2em; 
            border-bottom: 1px solid {colors['header_border']}; 
            padding-bottom: 10px; 
        }}
        h2 {{ 
            font-size: 1.5em; 
            border-bottom: 1px solid {colors['header_border']}; 
            padding-bottom: 8px; 
        }}
        h3 {{ font-size: 1.25em; }}
        code {{ 
            background-color: {colors['code_inline_bg']}; 
            padding: 3px 6px; 
            border-radius: 6px; 
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 85%;
        }}
        pre {{ 
            background-color: {colors['pre_bg']}; 
            padding: 16px; 
            border-radius: 6px; 
            overflow-x: auto;
            margin: 16px 0;
            border: 1px solid {colors['pre_border']};
        }}
        pre code {{
            background-color: transparent;
            padding: 0;
        }}
        .codehilite {{ 
            background-color: {colors['pre_bg']}; 
            padding: 16px; 
            border-radius: 6px; 
            overflow-x: auto;
            margin: 16px 0;
            border: 1px solid {colors['pre_border']};
        }}
        /* Syntax highlighting for dark theme */
        .codehilite .k {{ color: #ff7b72; font-weight: bold; }} /* keywords */
        .codehilite .s {{ color: #a5c261; }} /* strings */
        .codehilite .c {{ color: #8b949e; font-style: italic; }} /* comments */
        .codehilite .nf {{ color: #d2a8ff; }} /* function names */
        .codehilite .nb {{ color: #79c0ff; }} /* built-ins */
        blockquote {{ 
            border-left: 4px solid {colors['blockquote_border']}; 
            margin-left: 0; 
            padding-left: 16px; 
            color: {colors['blockquote_text']};
            margin: 16px 0;
        }}
        table {{ 
            border-collapse: collapse; 
            width: 100%; 
            margin: 16px 0;
        }}
        th, td {{ 
            border: 1px solid {colors['table_border']}; 
            padding: 8px 12px; 
            text-align: left; 
        }}
        th {{ 
            background-color: {colors['table_header_bg']}; 
            font-weight: 600;
        }}
        ul, ol {{ margin: 16px 0; padding-left: 32px; }}
        li {{ margin: 4px 0; }}
        p {{ margin: 16px 0; }}
        a {{ color: {colors['link_color']}; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        strong {{ font-weight: 600; }}
        em {{ font-style: italic; }}
        img {{ max-width: 100%; height: auto; }}
        hr {{ border: none; border-top: 1px solid {colors['hr_color']}; margin: 24px 0; }}
        
        /* Light theme syntax highlighting */
        .light .codehilite .k {{ color: #d73a49; font-weight: bold; }} /* keywords */
        .light .codehilite .s {{ color: #032f62; }} /* strings */
        .light .codehilite .c {{ color: #6a737d; font-style: italic; }} /* comments */
        .light .codehilite .nf {{ color: #6f42c1; }} /* function names */
        .light .codehilite .nb {{ color: #005cc5; }} /* built-ins */
    </style>
</head>
<body class="{theme}">
{html_content}
</body>
</html>"""
    return full_html


def open_in_browser(html_content, filename):
    """Save HTML to temporary file and open in browser"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html_content)
        temp_path = f.name
    
    print(f"Opening {filename} in your default browser...")
    print(f"Temporary HTML file: {temp_path}")
    webbrowser.open(f'file://{temp_path}')
    
    return temp_path


def main():
    try:
        args = parse_arguments()
        
        # Check if file exists and is a markdown file
        if not os.path.exists(args.markdown_file):
            print(f"Error: File '{args.markdown_file}' does not exist", file=sys.stderr)
            sys.exit(1)
        
        if not args.markdown_file.lower().endswith('.md'):
            print(f"Warning: File '{args.markdown_file}' does not have .md extension")
        
        # Read markdown content
        markdown_content = read_markdown_file(args.markdown_file)
        
        # Convert to HTML with selected theme
        html_content = convert_markdown_to_html(markdown_content, args.theme)
        
        # Open in browser
        filename = Path(args.markdown_file).name
        temp_path = open_in_browser(html_content, filename)
        
        print(f"Theme: {args.theme}")
        print(f"Markdown file rendered successfully!")
        print(f"Note: The temporary HTML file will remain until you restart your computer.")
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except PermissionError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()