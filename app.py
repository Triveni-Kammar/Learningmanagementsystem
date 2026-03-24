import os
import hashlib
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from openai import OpenAI

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'default-random-secret-key-for-dev')  # In production, set this env var

# Configure session cookies for better persistence
app.config['SESSION_COOKIE_NAME'] = 'codecanvas_session'
app.config['SESSION_PERMANENT'] = True  # Make sessions persistent by default
app.config['SESSION_PERMANENT_SESSION_LIFETIME'] = 86400  # 24 hours in seconds
app.config['SESSION_USE_SIGNER'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = False  # Set to True in production with HTTPS
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_REFRESH_EACH_REQUEST'] = True  # Refresh session on each request

# Global dictionary to store user credentials (simple storage)
users = {}

print(f"DEBUG: Initial users dictionary (empty): {users}")

# Use API key from environment variable (Required for security)
HF_TOKEN = os.environ.get("HF_TOKEN")
client = None

if HF_TOKEN:
    try:
        client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=HF_TOKEN,
        )
        print("✅ OpenAI client initialized successfully.")
    except Exception as e:
        print(f"❌ Failed to initialize OpenAI client: {e}")
else:
    print("⚠️ HF_TOKEN environment variable not set. AI features will be disabled.")

# LMS Context for CodeCanvas
LMS_CONTEXT = """You are an AI learning assistant for CodeCanvas, an online Learning Management System (LMS). 
Your role is to help students with:
- Course recommendations based on their interests
- Explaining concepts from various subjects (programming, data science, AI, web development, etc.)
- Providing study tips and learning strategies
- Answering questions about course content
- Helping with coding problems and debugging
- Suggesting learning paths and resources

Be friendly, professional, and helpful. Keep responses concise but informative."""

@app.route("/")
def home():
    print(f"=== HOME ROUTE DEBUG ===")
    print(f"Full session object: {session}")
    print(f"Session as dict: {dict(session)}")
    print(f"Session keys: {list(session.keys())}")
    print(f"'user' in session: {'user' in session}")
    print(f"session.get('user'): {session.get('user')}")
    print(f"Session permanent: {session.permanent}")
    print(f"Session created at: {session.get('_created_at')}")
    print(f"Session modified at: {session.get('_modified_at')}")
    print(f"======================")
    
    # Pass session data to template for debugging
    return render_template("index.html", debug_session=dict(session))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()  # Normalize email
        password = request.form.get("password", "").strip()  # Strip password spaces
        
        print(f"DEBUG: Login - Email: '{email}', Password: '{password}'")
        print(f"DEBUG: Current users during login: {users}")
        
        if not email or not password:
            return render_template("login.html", error="Please fill in all fields")
        
        # Correct login condition
        if email in users and users[email] == password:
            print(f"DEBUG: Login successful! Email: {email}")
            
            # Store user login state in session
            session['user'] = email
            session['user_id'] = email
            session['user_email'] = email
            session['user_name'] = email.split('@')[0]  # Use email prefix as name
            
            print(f"DEBUG: Session stored: {dict(session)}")
            print(f"DEBUG: Session permanent: {session.permanent}")
            print(f"DEBUG: Session created at: {session.get('_created_at')}")
            
            # Make session persistent
            session.permanent = True
            
            return redirect(url_for('home'))
        else:
            print(f"DEBUG: Login failed. Email in users: {email in users}")
            if email in users:
                print(f"DEBUG: Stored password: '{users[email]}', Entered: '{password}'")
            return render_template("login.html", error="Invalid email or password")
    
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()  # Normalize email
        password = request.form.get("password", "").strip()  # Strip password spaces
        confirm_password = request.form.get("confirmPassword", "").strip()
        
        print(f"DEBUG: Signup - Email: '{email}', Password: '{password}'")
        print(f"DEBUG: Current users before signup: {users}")
        
        # Validation
        if not name or not email or not password:
            return render_template("signup.html", error="All fields are required")
        
        if password != confirm_password:
            return render_template("signup.html", error="Passwords do not match")
        
        if len(password) < 6:
            return render_template("signup.html", error="Password must be at least 6 characters")
        
        # Check if user already exists
        if email in users:
            print(f"DEBUG: Email {email} already exists")
            return render_template("signup.html", error="Email already registered")
        
        # Store user in global dictionary
        users[email] = password
        
        print(f"DEBUG: User stored successfully. Users after signup: {users}")
        print(f"DEBUG: Stored - Email: '{email}', Password: '{users[email]}'")
        
        return render_template("login.html", success="Account created successfully! Please login.")
    
    return render_template("signup.html")

@app.route("/debug-session")
def debug_session():
    # Comprehensive session debugging
    session_info = {
        'session_object': str(session),
        'session_dict': dict(session),
        'session_keys': list(session.keys()),
        'user_in_session': 'user' in session,
        'user_value': session.get('user'),
        'session_permanent': session.permanent,
        'session_created': session.get('_created_at'),
        'session_modified': session.get('_modified_at'),
        'session_id': session.get('_id'),
        'session_cookie_name': session.get('cookie_name')
    }
    
    print(f"=== SESSION DEBUG ===")
    for key, value in session_info.items():
        print(f"{key}: {value}")
    print(f"======================")
    
    return f"""
    <h1>Session Debug Information</h1>
    <h2>Current Session State</h2>
    <ul>
        <li><strong>Session Object:</strong> {session_info['session_object']}</li>
        <li><strong>Session Dict:</strong> {session_info['session_dict']}</li>
        <li><strong>Session Keys:</strong> {session_info['session_keys']}</li>
        <li><strong>User in Session:</strong> {session_info['user_in_session']}</li>
        <li><strong>User Value:</strong> {session_info['user_value']}</li>
        <li><strong>Session Permanent:</strong> {session_info['session_permanent']}</li>
        <li><strong>Session Created:</strong> {session_info['session_created']}</li>
        <li><strong>Session Modified:</strong> {session_info['session_modified']}</li>
    </ul>
    
    <h2>Test Actions</h2>
    <a href="{ url_for('set_session') }">Set Test Session</a> | 
    <a href="{ url_for('clear_session') }">Clear Session</a> | 
    <a href="{ url_for('home') }">Back to Home</a>
    
    <h2>Current User in Templates</h2>
    <p>Check if templates show correct authentication state:</p>
    """

@app.route("/clear-session")
def clear_session():
    # Clear all session data
    session.clear()
    print(f"DEBUG: Session cleared: {dict(session)}")
    return redirect(url_for('home'))

@app.route("/set-session")
def set_session():
    # Manually set session for testing
    session['user'] = 'test@example.com'
    session['user_id'] = 'test@example.com'
    session['user_email'] = 'test@example.com'
    session['user_name'] = 'test'
    
    print(f"DEBUG: Manual session set: {dict(session)}")
    return redirect(url_for('home'))

@app.route("/test-session")
def test_session():
    # Test session functionality
    session['test'] = 'working'
    return f"""
    <h1>Session Test</h1>
    <p>Session data: {dict(session)}</p>
    <p>Test value: {session.get('test')}</p>
    <p>User in session: {'user' in session}</p>
    <p>User value: {session.get('user')}</p>
    <a href="/">Go to Home</a>
    """

@app.route("/logout")
def logout():
    # Clear user session
    session.pop('user', None)
    session.pop('user_id', None)
    session.pop('user_email', None)
    session.pop('user_name', None)
    
    print(f"DEBUG: User logged out, session cleared")
    return redirect(url_for('home'))

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/certificates")
def certificates():
    return render_template("certificates.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

@app.route("/learning")
def learning():
    return render_template("learning.html")

@app.route("/mycourses")
def mycourses():
    return render_template("mycourses.html")

@app.route("/payment-success")
def payment_success():
    return render_template("payment-success.html")

@app.route("/course-player")
def course_player():
    return render_template("course-player.html")

@app.route("/course-detail")
def course_detail():
    return render_template("course-detail.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

@app.route("/ai-assistant")
def ai_assistant():
    return render_template("ai-assistant.html")

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "AI Assistant is currently unavailable (HF_TOKEN not configured)."}), 503

    data = request.get_json()
    user_message = data.get("message", "")

    try:
        completion = client.chat.completions.create(
            model="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B", # <-- Recommended reliable model
            messages=[
                {"role": "system", "content": LMS_CONTEXT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,  # Optional: adds a bit of creativity
            max_tokens=500    # Optional: sets a max response length
        )
        reply = completion.choices[0].message.content
        print(f"🤖 AI Response: {reply[:100]}...")
        return jsonify({"reply": reply})
    except Exception as e:
        print(f"❌ Chat Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=False, host='0.0.0.0', port=5000)
