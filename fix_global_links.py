import os, glob

for filepath in glob.glob('templates/*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = False
    
    replacements = {
        'href="/my-courses"': 'href="{{ url_for(\'mycourses\') }}"',
        'href="/dashboard"': 'href="{{ url_for(\'dashboard\') }}"',
        'href="/certificates"': 'href="{{ url_for(\'certificates\') }}"',
        'href="/settings"': 'href="{{ url_for(\'settings\') }}"',
        'href="/courses"': 'href="{{ url_for(\'courses\') }}"',
    }
    
    for old, new in replacements.items():
        if old in content:
            content = content.replace(old, new)
            modified = True
            
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed navigation links in {filepath}")
