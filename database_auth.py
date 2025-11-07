import streamlit as st
import sqlite3
import bcrypt
import re

def init_db():
    """Initialize SQLite database for users"""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    """Verify password against hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def register_user(username, password, email=""):
    """Register a new user"""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    try:
        # Validate username
        if not re.match("^[a-zA-Z0-9_]{3,20}$", username):
            return False, "Username must be 3-20 characters (letters, numbers, underscore)"
        
        # Validate password strength
        if len(password) < 6:
            return False, "Password must be at least 6 characters"
        
        hashed_pw = hash_password(password)
        c.execute('INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)', 
                 (username, hashed_pw, email))
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        return False, "Username already exists"
    except Exception as e:
        return False, f"Registration error: {str(e)}"
    finally:
        conn.close()

def authenticate_user(username, password):
    """Authenticate user credentials"""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('SELECT password_hash FROM users WHERE username = ?', (username,))
    result = c.fetchone()
    conn.close()
    
    if result and verify_password(password, result[0]):
        return True, "Login successful!"
    return False, "Invalid username or password"

def auth_guard():
    """Main authentication guard function"""
    # Initialize database
    init_db()
    
    # Initialize session state
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
        st.session_state.username = ""
        st.session_state.user_id = ""
    
    # Show login/register if not authenticated
    if not st.session_state.authenticated:
        st.sidebar.title("🔐 User Authentication")
        tab1, tab2 = st.sidebar.tabs(["Login", "Register"])
        
        with tab1:
            st.subheader("Login to Your Account")
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_pass")
            
            if st.button("Login", key="login_btn", type="primary"):
                if username and password:
                    success, message = authenticate_user(username, password)
                    if success:
                        st.session_state.authenticated = True
                        st.session_state.username = username
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.warning("Please enter both username and password")
        
        with tab2:
            st.subheader("Create New Account")
            new_user = st.text_input("Username", key="reg_user")
            new_pass = st.text_input("Password", type="password", key="reg_pass")
            confirm_pass = st.text_input("Confirm Password", type="password", key="reg_conf")
            email = st.text_input("Email (optional)", key="reg_email")
            
            if st.button("Register", key="reg_btn", type="primary"):
                if new_pass != confirm_pass:
                    st.error("Passwords don't match")
                else:
                    success, message = register_user(new_user, new_pass, email)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)
        
        # Show main app content only after authentication
        st.title("🌾 Crop Yield Predictor")
        st.warning("🔐 Please login or register to access the prediction tool.")
        st.info("""
        **Features available after login:**
        - Crop yield predictions
        - Historical data analysis  
        - Personalized dashboard
        """)
        st.stop()
    
    else:
        # User is authenticated - show user info and logout
        st.sidebar.success(f"👋 Welcome, {st.session_state.username}!")
        
        # User menu
        with st.sidebar.expander("Account Settings"):
            st.write(f"**Username:** {st.session_state.username}")
            st.write(f"**Status:** ✅ Authenticated")
            
            if st.button("Logout", key="logout_btn"):
                st.session_state.authenticated = False
                st.session_state.username = ""
                st.session_state.user_id = ""
                st.rerun()