import os
import glob

base_dir = r"c:\Users\Projects\LearningManagement"
templates_dir = os.path.join(base_dir, 'templates')

for path in glob.glob(os.path.join(templates_dir, '*.html')):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove the script inclusions
    content = content.replace("<script src=\"{{ url_for('static', filename='js/api.js') }}\"></script>", "")
    content = content.replace("<script src=\"{{ url_for('static', filename='js/auth.js') }}\"></script>", "")
    content = content.replace("<script src=\"/static/js/api.js\"></script>", "")
    content = content.replace("<script src=\"/static/js/auth.js\"></script>", "")
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Stripped all auth.js and api.js scripts!")
