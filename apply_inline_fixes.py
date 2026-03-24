import os
import re

base_dir = r"c:\Users\Projects\LearningManagement"
templates_dir = os.path.join(base_dir, 'templates')

# 1. Rename my-courses.html to mycourses.html
old_mycourses = os.path.join(templates_dir, 'my-courses.html')
new_mycourses = os.path.join(templates_dir, 'mycourses.html')
if os.path.exists(old_mycourses):
    os.rename(old_mycourses, new_mycourses)

# 2. Update app.py
app_py_path = os.path.join(base_dir, 'app.py')
with open(app_py_path, 'r', encoding='utf-8') as f:
    app_content = f.read()

app_content = app_content.replace('@app.route("/my-courses")', '@app.route("/mycourses")')
app_content = app_content.replace('def my_courses():', 'def mycourses():')
app_content = app_content.replace('render_template("my-courses.html")', 'render_template("mycourses.html")')

with open(app_py_path, 'w', encoding='utf-8') as f:
    f.write(app_content)

# 3. Update dashboard.html to use url_for('mycourses') and remove any references to url_for('my_courses') or "/mycourses.html"
dashboard_path = os.path.join(templates_dir, 'dashboard.html')
with open(dashboard_path, 'r', encoding='utf-8') as f:
    dashboard_content = f.read()
    
dashboard_content = dashboard_content.replace('url_for(\'my_courses\')', 'url_for(\'mycourses\')')
dashboard_content = dashboard_content.replace('href="mycourses.html"', 'href="{{ url_for(\'mycourses\') }}"')
dashboard_content = dashboard_content.replace('href="certificates.html"', 'href="{{ url_for(\'certificates\') }}"')
dashboard_content = dashboard_content.replace('href="settings.html"', 'href="{{ url_for(\'settings\') }}"')

with open(dashboard_path, 'w', encoding='utf-8') as f:
    f.write(dashboard_content)

# 4. Update templates to have the jinja session logic and remove local storage JS
target_templates = ['index.html', 'about.html', 'courses.html', 'contact.html', 'login.html', 'signup.html']

jinja_auth_links = """<div class="nav-links" id="auth-links">
                {% if 'user' in session %}
                    <a href="{{ url_for('dashboard') }}">Dashboard</a>
                    <a href="{{ url_for('logout') }}">Logout</a>
                {% else %}
                    <a href="{{ url_for('login') }}">Login</a>
                    <a href="{{ url_for('signup') }}" class="btn-primary">Sign Up</a>
                {% endif %}
            </div>"""

for t in target_templates:
    path = os.path.join(templates_dir, t)
    if not os.path.exists(path):
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = re.sub(r'<div class="nav-links" id="auth-links">.*?</div>', jinja_auth_links, content, flags=re.DOTALL)
    
    # Remove script blocks containing localStorage.getItem('lms_user')
    content = re.sub(r'<script>[^<]*?localStorage\.getItem\(\'lms_user\'\)[^<]*?logout\(\)[^<]*?</script>', '', content, flags=re.DOTALL)
    content = re.sub(r'<script>[^<]*?updateAuthLinks[^<]*?localStorage\.getItem\(\'lms_user\'\)[^<]*?</script>', '', content, flags=re.DOTALL)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Done applying inline fixes.")
