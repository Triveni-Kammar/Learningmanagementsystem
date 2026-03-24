import os
import re

base_dir = r"c:\Users\Projects\LearningManagement"
templates_dir = os.path.join(base_dir, 'templates')

def fix_courses():
    path = os.path.join(templates_dir, 'courses.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace addToCart logic for user
    old_logic = """            let user = null;
            try {
                const userStr = localStorage.getItem('lms_user');
                if (userStr && userStr !== 'undefined') user = JSON.parse(userStr);
            } catch(e) {}"""
    new_logic = "            let user = {% if 'user' in session %}true{% else %}false{% endif %};"
    content = content.replace(old_logic, new_logic)

    # 2. Remove the auth-links overwrite
    # It might span multiple lines, so we regex it.
    content = re.sub(r'try \{\s*const user = JSON\.parse\(localStorage\.getItem\(\'lms_user\'\) \|\| \'null\'\);\s*if \(user && user\.email\) \{\s*document\.getElementById\(\'auth-links\'\)\.innerHTML = `[^`]+`;\s*\}\s*\} catch\(e\) \{\}', '', content, flags=re.DOTALL)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def fix_course_detail():
    path = os.path.join(templates_dir, 'course-detail.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace addToCart logic
    old_logic = "const user = localStorage.getItem('lms_user');"
    new_logic = "const user = {% if 'user' in session %}true{% else %}false{% endif %};"
    content = content.replace(old_logic, new_logic)

    # 2. Remove auth-links overwrite
    content = re.sub(r'// Check if user is logged in\s*const user = localStorage\.getItem\(\'lms_user\'\);\s*if \(user\) \{\s*document\.getElementById\(\'auth-links\'\)\.innerHTML = `[^`]+`;\s*\}', '', content, flags=re.DOTALL)
    
    # 3. There is a `const user = localStorage.getItem('lms_user');` right above this regex capture, so let's make sure we don't accidentally do #1 twice if it overlaps, but we matched the exact string in #1 globally. Wait, regex for #2 will not match if #1 replaced `user` line!
    # Let me just re-read the original file state to be safe. 
    pass

# We will just rewrite the python logic safely.
def safe_fix_course_detail():
    path = os.path.join(templates_dir, 'course-detail.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Find addToCart explicitly
    content = re.sub(r'function addToCart\(courseId\) \{\s*const user = localStorage\.getItem\(\'lms_user\'\);', 
                     r'function addToCart(courseId) {\n            const user = {% if "user" in session %}true{% else %}false{% endif %};', 
                     content)
                     
    # Remove auth-links override block
    content = re.sub(r'// Check if user is logged in\s*const user = localStorage\.getItem\(\'lms_user\'\);\s*if \(user\) \{\s*document\.getElementById\(\'auth-links\'\)\.innerHTML = `[^`]+`;\s*\}', '', content, flags=re.DOTALL | re.IGNORECASE)

    # Let's cleanly fix any residual auth override if the exact matched failed
    content = re.sub(r'const user = localStorage\.getItem\(\'lms_user\'\);\s*if \(user\) \{\s*document\.getElementById\(\'auth-links\'\)\.innerHTML = `[\s\S]*?`;\s*\}', '', content)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_courses()
safe_fix_course_detail()
print("Fixed cart auth successfully!")
