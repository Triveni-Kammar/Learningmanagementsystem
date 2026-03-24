import os
import re

def replace_in_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern for href="..." or action="..."
    pattern_html = r'(href|action)=([\'"])(?:\.\./|\./|/pages/)?([a-zA-Z0-9_-]+)\.html(\?[^\'"]*)?\2'
    
    def repl_html(m):
        attr = m.group(1)
        quote = m.group(2)
        filename = m.group(3)
        query = m.group(4) or ''
        route = '/' if filename in ['index', 'home'] else f'/{filename}'
        return f'{attr}={quote}{route}{query}{quote}'

    new_content = re.sub(pattern_html, repl_html, content)
    
    # Pattern for window.location.href = '...'
    pattern_js = r'(window\.location\.href)\s*=\s*([\'"`])(?:\.\./|\./|/pages/)?([a-zA-Z0-9_-]+)\.html(\?[^\'"`]*)?\2'
    
    def repl_js(m):
        quote = m.group(2)
        filename = m.group(3)
        query = m.group(4) or ''
        route = '/' if filename in ['index', 'home'] else f'/{filename}'
        return f'window.location.href = {quote}{route}{query}{quote}'
        
    new_content = re.sub(pattern_js, repl_js, new_content)
    
    if content != new_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

base_dir = r"c:\Users\Projects\LearningManagement"

# Process templates directory
templates_dir = os.path.join(base_dir, 'templates')
for root, dirs, files in os.walk(templates_dir):
    for file in files:
        if file.endswith('.html'):
            replace_in_file(os.path.join(root, file))

# Process JS directories
for js_dir_name in ['static/js', 'js']:
    js_dir = os.path.join(base_dir, js_dir_name)
    if os.path.exists(js_dir):
        for root, dirs, files in os.walk(js_dir):
            for file in files:
                if file.endswith('.js'):
                    replace_in_file(os.path.join(root, file))

print("Done fixing links.")
