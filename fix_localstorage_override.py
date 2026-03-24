import os, re, glob

# The targeted python Jinja assignment block to overwrite the stale local storage JS variables
JINJA_USER_BLOCK = """            {% if "user" in session %}
            const user = {
                name: '{{ session.get("user_name", "Student") }}',
                email: '{{ session.get("user_email", "") }}',
                avatar: '{{ session.get("user_name", "St")[0]|upper }}'
            };
            {% else %}
            const user = {
                name: 'Student User',
                email: 'student@codecanvas.com',
                avatar: 'SU'
            };
            {% endif %}"""

pattern = re.compile(r"const\s+user\s*=\s*JSON\.parse\(localStorage\.getItem\('lms_user'\)\)\s*\|\|\s*\{[\s\S]*?\};", re.DOTALL)

for filepath in glob.glob('templates/*.html'):
    if filepath.endswith('dashboard.html') or filepath.endswith('settings.html') or filepath.endswith('mycourses.html'):
        continue  # Already fixed
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if "localStorage.getItem('lms_user')" in content:
        print(f"Fixing {filepath}...")
        new_content = pattern.sub(JINJA_USER_BLOCK, content)
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Successfully fixed {filepath}")
        else:
            print(f"Could not cleanly regex replace in {filepath}")
