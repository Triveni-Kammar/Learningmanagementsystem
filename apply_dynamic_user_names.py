import os

base_dir = r"c:\Users\Projects\LearningManagement"
templates_dir = os.path.join(base_dir, 'templates')

target_templates = ['dashboard.html', 'settings.html', 'mycourses.html', 'certificates.html']

for t in target_templates:
    path = os.path.join(templates_dir, t)
    if not os.path.exists(path):
        continue
    
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replacing the sidebar initials JD:
    content = content.replace(
        '<div class="user-avatar-small" id="sidebarAvatar">JD</div>', 
        '<div class="user-avatar-small" id="sidebarAvatar">{{ session.get("user_name", "U")[0]|upper }}</div>'
    )
    
    # Replacing the top navbar initials JD:
    content = content.replace(
        '<div class="user-avatar" id="headerAvatar">JD</div>', 
        '<div class="user-avatar" id="headerAvatar">{{ session.get("user_name", "U")[0]|upper }}</div>'
    )
    
    # Replacing the names in the sidebar and main settings forms:
    content = content.replace(
        '<div class="user-name" id="sidebarName">John Doe</div>', 
        '<div class="user-name" id="sidebarName">{{ session.get("user_name", "Student") }}</div>'
    )
    
    # Dashboard Welcome
    content = content.replace(
        '<h1>Welcome back, <span>John Doe</span></h1>',
        '<h1>Welcome back, <span>{{ session.get("user_name", "Student") }}</span></h1>'
    )
    content = content.replace(
        '<p id="userEmail">john.doe@example.com</p>',
        '<p id="userEmail">{{ session.get("user_email", "student@example.com") }}</p>'
    )
    
    # Settings Page inputs
    content = content.replace(
        '<input type="text" class="form-control" id="profileName" value="John Doe">',
        '<input type="text" class="form-control" id="profileName" value="{{ session.get("user_name", "Student") }}">'
    )
    content = content.replace(
        '<input type="email" class="form-control" id="profileEmail" value="john.doe@example.com">',
        '<input type="email" class="form-control" id="profileEmail" value="{{ session.get("user_email", "student@example.com") }}">'
    )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Done making dynamic display string substitutions.")
