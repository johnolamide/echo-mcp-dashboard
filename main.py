import streamlit as st
from config.settings import settings
from utils.auth import is_authenticated, get_current_user, logout_user

# Configure page
st.set_page_config(
    page_title=settings.APP_NAME,
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        padding: 1rem 0;
        border-bottom: 2px solid #f0f2f6;
        margin-bottom: 2rem;
    }
    .sidebar-header {
        padding: 1rem 0;
        border-bottom: 1px solid #f0f2f6;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #e9ecef;
    }
</style>
""", unsafe_allow_html=True)

def show_sidebar():
    """Render sidebar with navigation"""
    with st.sidebar:
        st.markdown('<div class="sidebar-header">', unsafe_allow_html=True)
        st.title("🚀 Echo MCP")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if is_authenticated():
            user = get_current_user()
            st.markdown("### 👤 Welcome!")
            if user:
                st.write(f"**{user.get('firstname', 'User')} {user.get('lastname', '')}**")
                st.caption(f"@{user.get('username', 'user')}")
            
            st.markdown("---")
            
            # Navigation menu
            current_query_page = st.query_params.get("page", "dashboard")
            page_options = ["🏠 Dashboard", "💬 Chat", "🍕 Food", "🚗 Rides", "👤 Profile"]
            
            # Map query params to selectbox index
            page_map = {
                "dashboard": 0,
                "chat": 1, 
                "food": 2,
                "rides": 3,
                "profile": 4
            }
            
            default_index = page_map.get(current_query_page, 0)
            
            page = st.selectbox(
                "Navigate to:",
                page_options,
                index=default_index,
                key="navigation"
            )
            
            st.markdown("---")
            
            if st.button("🚪 Logout", use_container_width=True):
                logout_user()
            
            return page.split(" ", 1)[1]  # Return page name without emoji
        else:
            st.markdown("### 🔐 Authentication")
            return "Login"

def show_login_page():
    """Show login and registration page"""
    st.markdown('<div class="main-header">', unsafe_allow_html=True)
    st.title("🔐 Login to Echo MCP")
    st.markdown("Access your multi-service platform")
    st.markdown('</div>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login")
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="your.email@example.com")
            submitted = st.form_submit_button("Login", use_container_width=True)
            
            if submitted and email:
                from utils.auth import login_user
                if login_user(email):
                    st.rerun()
    
    with tab2:
        st.subheader("Create Account")
        with st.form("register_form"):
            username = st.text_input("Username")
            firstname = st.text_input("First Name")
            lastname = st.text_input("Last Name")
            email = st.text_input("Email")
            
            submitted = st.form_submit_button("Register", use_container_width=True)
            
            if submitted and all([username, firstname, lastname, email]):
                from utils.auth import register_user
                user_data = {
                    "username": username,
                    "firstname": firstname,
                    "lastname": lastname,
                    "email": email
                }
                register_user(user_data)

def show_dashboard():
    """Show main dashboard"""
    st.markdown('<div class="main-header">', unsafe_allow_html=True)
    st.title("🏠 Dashboard")
    st.markdown("Welcome to your Echo MCP control center")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Quick stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("💬 Chat Rooms", "—", help="Total chat rooms available")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("🍕 Orders", "—", help="Your food orders")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("🚗 Rides", "—", help="Your ride bookings")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("👥 Users", "—", help="Platform users")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick actions
    st.subheader("Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💬 Open Chat", use_container_width=True, key="quick_chat"):
            st.query_params["page"] = "chat"
            st.rerun()
    
    with col2:
        if st.button("🍕 Order Food", use_container_width=True, key="quick_food"):
            st.query_params["page"] = "food"
            st.rerun()
    
    with col3:
        if st.button("🚗 Book Ride", use_container_width=True, key="quick_ride"):
            st.query_params["page"] = "rides"
            st.rerun()
    
    # Recent activity placeholder
    st.markdown("---")
    st.subheader("📊 Recent Activity")
    st.info("🚧 Activity feed coming soon...")

def main():
    """Main application logic"""
    # Show sidebar and get selected page
    current_page = show_sidebar()
    
    # Route to appropriate page
    if not is_authenticated():
        show_login_page()
    elif current_page == "Dashboard":
        show_dashboard()
    elif current_page == "Chat":
        # Import and show chat page
        try:
            from pages.chat import show_chat_page
            show_chat_page()
        except ImportError:
            st.error("Chat page not available")
    elif current_page == "Food":
        # Import and show food page
        try:
            from pages.food import show_food_page
            show_food_page()
        except ImportError:
            st.error("Food page not available")
    elif current_page == "Rides":
        # Import and show rides page
        try:
            from pages.rides import show_rides_page
            show_rides_page()
        except ImportError:
            st.error("Rides page not available")
    elif current_page == "Profile":
        # Import and show profile page
        try:
            from pages.profile import show_profile_page
            show_profile_page()
        except ImportError:
            st.error("Profile page not available")

if __name__ == "__main__":
    main()
