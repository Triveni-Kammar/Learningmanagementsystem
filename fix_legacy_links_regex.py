import os, glob, re

# Comprehensive list of patterns to match variations of old broken links
patterns = {
    r'href=["\']/?my-courses["\']': 'href="{{ url_for(\'mycourses\') }}"',
    r'href=["\']/?mycourses\.html["\']': 'href="{{ url_for(\'mycourses\') }}"',
    r'href=["\']/?dashboard\.html["\']': 'href="{{ url_for(\'dashboard\') }}"',
    r'href=["\']/?certificates\.html["\']': 'href="{{ url_for(\'certificates\') }}"',
    r'href=["\']/?settings\.html["\']': 'href="{{ url_for(\'settings\') }}"',
    r'href=["\']/?about\.html["\']': 'href="{{ url_for(\'about\') }}"',
    r'href=["\']/?courses\.html["\']': 'href="{{ url_for(\'courses\') }}"',
    r'href=["\']/?index\.html["\']': 'href="{{ url_for(\'home\') }}"',
}

for filepath in glob.glob('templates/*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = False
    for pattern, replacement in patterns.items():
        if re.search(pattern, content):
            content = re.sub(pattern, replacement, content)
            modified = True
            
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed legacy links in {filepath}")
