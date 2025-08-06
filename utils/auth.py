import streamlit as st
from typing import Optional, Dict, Any
from services.api_client import api_client


def is_authenticated() -> bool:
    """Check if user is authenticated"""
    return "access_token" in st.session_state and "user_data" in st.session_state


def get_current_user() -> Optional[Dict[str, Any]]:
    """Get current user data from session"""
    return st.session_state.get("user_data")


def require_authentication():
    """Decorator-like function to require authentication for a page"""
    if not is_authenticated():
        st.warning("Please login to access this page")
        st.stop()


def login_user(email: str) -> bool:
    """Login user and store session data"""
    try:
        # Attempt login
        result = api_client.login(email)
        if result and "access_token" in result:
            st.session_state.access_token = result["access_token"]
            
            # Get user data
            user_data = api_client.get_current_user()
            if user_data:
                st.session_state.user_data = user_data
                st.success(f"Welcome back, {user_data.get('firstname', 'User')}!")
                return True
        
        st.error("Login failed. Please check your credentials.")
        return False
    except Exception as e:
        st.error(f"Login error: {str(e)}")
        return False


def logout_user():
    """Logout user and clear session"""
    try:
        if is_authenticated():
            api_client.logout()
        
        # Clear session state
        for key in ["access_token", "user_data"]:
            if key in st.session_state:
                del st.session_state[key]
        
        st.success("Logged out successfully!")
        st.rerun()
    except Exception as e:
        st.error(f"Logout error: {str(e)}")


def register_user(user_data: Dict[str, Any]) -> bool:
    """Register a new user"""
    try:
        result = api_client.register_user(user_data)
        if result:
            st.success("Registration successful! You can now login.")
            return True
        return False
    except Exception as e:
        st.error(f"Registration error: {str(e)}")
        return False
