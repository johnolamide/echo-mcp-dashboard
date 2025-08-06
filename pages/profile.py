import streamlit as st
from utils.auth import require_authentication, get_current_user
from services.api_client import api_client


def show_profile_page():
    """Show user profile page"""
    require_authentication()
    
    st.title("👤 Profile")
    st.markdown("Manage your account settings and information")
    
    current_user = get_current_user()
    if not current_user:
        st.error("Unable to load user data")
        return
    
    # Profile tabs
    tab1, tab2, tab3 = st.tabs(["📋 Profile Info", "⚙️ Settings", "📊 Activity"])
    
    with tab1:
        show_profile_info(current_user)
    
    with tab2:
        show_settings()
    
    with tab3:
        show_activity_summary()


def show_profile_info(user: dict):
    """Show user profile information"""
    st.subheader("📋 Profile Information")
    
    # User avatar section
    col1, col2 = st.columns([1, 3])
    
    with col1:
        # User avatar placeholder
        username = user.get("username", "U")
        st.markdown(
            f"""
            <div style="width: 120px; height: 120px; border-radius: 50%; 
                       background-color: #0084ff; display: flex; align-items: center; 
                       justify-content: center; color: white; font-weight: bold; font-size: 48px;
                       margin: 20px auto;">
                {username[0].upper()}
            </div>
            """,
            unsafe_allow_html=True
        )
        
        if st.button("📷 Change Avatar", use_container_width=True):
            st.info("Avatar upload feature coming soon!")
    
    with col2:
        st.markdown("### User Details")
        
        # Display user information in a nice format
        info_container = st.container()
        with info_container:
            col_left, col_right = st.columns(2)
            
            with col_left:
                st.markdown("**First Name:**")
                st.write(user.get("firstname", "Not provided"))
                
                st.markdown("**Username:**")
                st.write(f"@{user.get('username', 'Not provided')}")
                
                st.markdown("**Account Status:**")
                if user.get("is_active", False):
                    st.success("✅ Active")
                else:
                    st.error("❌ Inactive")
            
            with col_right:
                st.markdown("**Last Name:**")
                st.write(user.get("lastname", "Not provided"))
                
                st.markdown("**Email:**")
                st.write(user.get("email", "Not provided"))
                
                st.markdown("**Member Since:**")
                created_at = user.get("created_at", "")
                if created_at:
                    try:
                        from datetime import datetime
                        dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                        st.write(dt.strftime("%B %d, %Y"))
                    except:
                        st.write(created_at)
                else:
                    st.write("Unknown")
    
    st.markdown("---")
    
    # Edit profile section
    with st.expander("✏️ Edit Profile"):
        st.markdown("*Profile editing functionality would be implemented here*")
        st.info("This would allow users to update their name, email, and other profile information.")
        
        # Placeholder form
        with st.form("edit_profile_form"):
            new_firstname = st.text_input("First Name", value=user.get("firstname", ""))
            new_lastname = st.text_input("Last Name", value=user.get("lastname", ""))
            new_email = st.text_input("Email", value=user.get("email", ""))
            
            if st.form_submit_button("💾 Save Changes"):
                st.info("Profile update functionality would be implemented here")


def show_settings():
    """Show user settings"""
    st.subheader("⚙️ Settings")
    
    # App preferences
    st.markdown("#### 🎨 App Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        theme = st.selectbox(
            "Theme",
            ["Auto", "Light", "Dark"],
            help="Choose your preferred theme"
        )
        
        language = st.selectbox(
            "Language",
            ["English", "Spanish", "French", "German"],
            help="Select your preferred language"
        )
    
    with col2:
        notifications = st.checkbox(
            "Enable Notifications",
            value=True,
            help="Receive notifications for messages and updates"
        )
        
        auto_refresh = st.checkbox(
            "Auto-refresh Chat",
            value=True,
            help="Automatically refresh chat messages"
        )
    
    st.markdown("---")
    
    # Privacy settings
    st.markdown("#### 🔒 Privacy Settings")
    
    show_online_status = st.checkbox(
        "Show Online Status",
        value=True,
        help="Let other users see when you're online"
    )
    
    allow_direct_messages = st.checkbox(
        "Allow Direct Messages",
        value=True,
        help="Allow other users to send you direct messages"
    )
    
    show_email = st.checkbox(
        "Show Email in Profile",
        value=False,
        help="Make your email visible to other users"
    )
    
    st.markdown("---")
    
    # Notification preferences
    st.markdown("#### 🔔 Notification Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        email_notifications = st.checkbox("Email Notifications", value=True)
        chat_notifications = st.checkbox("Chat Message Notifications", value=True)
    
    with col2:
        order_notifications = st.checkbox("Order Status Notifications", value=True)
        ride_notifications = st.checkbox("Ride Booking Notifications", value=True)
    
    st.markdown("---")
    
    # Save settings button
    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        st.success("Settings saved successfully!")
        # In a real app, these would be saved to the backend
    
    st.markdown("---")
    
    # Danger zone
    with st.expander("⚠️ Danger Zone", expanded=False):
        st.error("**Careful! These actions cannot be undone.**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Delete All Messages", use_container_width=True):
                st.error("This would delete all your chat messages")
        
        with col2:
            if st.button("❌ Delete Account", use_container_width=True):
                st.error("This would permanently delete your account")


def show_activity_summary():
    """Show user activity summary"""
    st.subheader("📊 Activity Summary")
    
    # Activity metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "💬 Messages Sent",
            "—",
            help="Total messages sent across all chats"
        )
    
    with col2:
        st.metric(
            "🍕 Food Orders",
            "—",
            help="Total number of food orders placed"
        )
    
    with col3:
        st.metric(
            "🚗 Rides Booked",
            "—",
            help="Total number of rides booked"
        )
    
    with col4:
        st.metric(
            "💰 Total Spent",
            "—",
            help="Total amount spent on orders and rides"
        )
    
    st.markdown("---")
    
    # Recent activity
    st.markdown("#### 🕐 Recent Activity")
    
    # Placeholder for recent activity
    activity_items = [
        {"icon": "💬", "action": "Sent a message in General Chat", "time": "2 hours ago"},
        {"icon": "🍕", "action": "Ordered from Pizza Palace", "time": "1 day ago"},
        {"icon": "🚗", "action": "Booked a ride to Central Park", "time": "3 days ago"},
        {"icon": "👤", "action": "Updated profile information", "time": "1 week ago"},
    ]
    
    for item in activity_items:
        col1, col2, col3 = st.columns([1, 4, 2])
        
        with col1:
            st.markdown(f"### {item['icon']}")
        
        with col2:
            st.write(item["action"])
        
        with col3:
            st.caption(item["time"])
        
        st.markdown("---")
    
    # Activity chart placeholder
    st.markdown("#### 📈 Activity Trends")
    st.info("📊 Activity charts and analytics coming soon!")
    
    # This is where you could add charts using plotly or matplotlib
    # For example:
    # - Messages sent over time
    # - Spending patterns
    # - Usage by feature
    
    st.markdown("---")
    
    # Export data
    st.markdown("#### 📥 Data Export")
    st.info("You can export your data for backup or analysis purposes")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 Export Messages", use_container_width=True):
            st.info("This would export all your chat messages as a CSV file")
    
    with col2:
        if st.button("🍕 Export Orders", use_container_width=True):
            st.info("This would export your order history as a CSV file")
    
    with col3:
        if st.button("📊 Export All Data", use_container_width=True):
            st.info("This would export all your account data as a ZIP file")
