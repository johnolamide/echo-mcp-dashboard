import streamlit as st
import time
from typing import Dict, Any, List
from utils.auth import require_authentication, get_current_user
from services.api_client import api_client
from components.ui import render_message, render_user_card, render_chat_room_card, show_empty_state


def show_chat_page():
    """Main chat page with rooms and direct messages"""
    require_authentication()
    
    st.title("💬 Chat")
    st.markdown("Connect with others in real-time")
    
    current_user = get_current_user()
    current_user_id = current_user.get("id") if current_user else None
    
    # Check if we should show a direct message conversation immediately
    if "dm_user_id" in st.session_state and "dm_username" in st.session_state:
        # Show a notification that chat has been initiated
        if "chat_tab_switch" in st.session_state:
            st.success(f"👋 Started a new conversation with @{st.session_state.dm_username}!")
            del st.session_state.chat_tab_switch
        
        # Show the DM conversation directly
        show_dm_conversation(st.session_state.dm_user_id, st.session_state.dm_username, current_user_id)
        return
    
    # Chat interface tabs
    tab1, tab2, tab3 = st.tabs(["Chat Rooms", "Direct Messages", "Users"])
    
    with tab1:
        show_chat_rooms(current_user_id)
    
    with tab2:
        show_direct_messages(current_user_id)
    
    with tab3:
        show_users_list(current_user_id)


def show_chat_rooms(current_user_id: int):
    """Show chat rooms interface"""
    st.subheader("💬 Chat Rooms")
    
    # Create new room section
    with st.expander("➕ Create New Room"):
        with st.form("create_room_form"):
            room_name = st.text_input("Room Name")
            room_description = st.text_area("Description (optional)")
            
            if st.form_submit_button("Create Room"):
                if room_name:
                    result = api_client.create_chat_room(room_name, room_description)
                    if result:
                        st.success(f"Room '{room_name}' created successfully!")
                        st.rerun()
    
    # Get and display rooms
    rooms = api_client.get_chat_rooms()
    
    if not rooms:
        show_empty_state("No chat rooms available", "💬")
        return
    
    # Room selection
    if "current_room_id" not in st.session_state:
        st.session_state.current_room_id = None
    
    # Display rooms
    selected_room = None
    for room in rooms:
        render_chat_room_card(room)
        if st.session_state.current_room_id == room.get("id"):
            selected_room = room
        st.markdown("---")
    
    # Show chat interface if room is selected
    if selected_room:
        show_room_chat(selected_room, current_user_id)


def show_room_chat(room: Dict[str, Any], current_user_id: int):
    """Show chat interface for a specific room"""
    room_id = room.get("id")
    room_name = room.get("name")
    
    st.markdown(f"### 🏠 {room_name}")
    
    # Back button
    if st.button("← Back to Rooms", key=f"back_to_rooms_{room_id}"):
        st.session_state.current_room_id = None
        st.rerun()
    
    # Messages container
    messages_container = st.container()
    
    # Get messages
    messages = api_client.get_chat_messages(room_id)
    
    with messages_container:
        if not messages:
            st.info("No messages yet. Be the first to say hello! 👋")
        else:
            # Display messages
            for message in reversed(messages):  # Show oldest first
                render_message(message, current_user_id)
    
    # Message input
    st.markdown("---")
    with st.form(f"send_message_form_{room_id}", clear_on_submit=True):
        message_content = st.text_area("Type your message...", height=80)
        
        col1, col2 = st.columns([1, 4])
        with col1:
            send_button = st.form_submit_button("Send 📤", use_container_width=True)
        
        if send_button and message_content.strip():
            result = api_client.send_chat_message(room_id, message_content.strip())
            if result:
                st.rerun()
    
    # Auto-refresh for new messages
    if st.button("🔄 Refresh Messages", key=f"refresh_room_{room_id}"):
        st.rerun()


def show_direct_messages(current_user_id: int):
    """Show direct messages interface"""
    st.subheader("💌 Direct Messages")
    
    # Get conversations
    conversations = api_client.get_conversations()
    
    # Check if we should show a specific DM conversation
    if "dm_user_id" in st.session_state and "dm_username" in st.session_state:
        show_dm_conversation(st.session_state.dm_user_id, st.session_state.dm_username, current_user_id)
        return
    
    if not conversations:
        show_empty_state("No conversations yet", "💌")
        st.info("Start a conversation by going to the Users tab and clicking the message button next to a user.")
        return
    
    st.markdown("#### Your Conversations")
    
    # Display conversations
    for conversation in conversations:
        with st.container():
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                username = conversation.get("username", "Unknown")
                full_name = f"{conversation.get('firstname', '')} {conversation.get('lastname', '')}".strip()
                st.markdown(f"**{full_name or username}**")
                st.caption(f"@{username}")
            
            with col2:
                last_message = conversation.get("last_message", "")
                if len(last_message) > 50:
                    last_message = last_message[:47] + "..."
                st.caption(last_message)
                
                last_message_at = conversation.get("last_message_at", "")
                if last_message_at:
                    st.caption(f"🕐 {last_message_at}")
            
            with col3:
                unread_count = conversation.get("unread_count", 0)
                if unread_count > 0:
                    st.markdown(f"🔴 **{unread_count}**")
                
                conversation_id = conversation.get('user_id') or f"conv_{hash(str(conversation))}"
                if st.button("Open", key=f"open_dm_{conversation_id}"):
                    st.session_state.dm_user_id = conversation.get("user_id")
                    st.session_state.dm_username = conversation.get("username")
                    st.rerun()
        
        st.markdown("---")


def show_dm_conversation(user_id: int, username: str, current_user_id: int):
    """Show direct message conversation with a specific user"""
    st.markdown(f"### 💌 Chat with @{username}")
    
    # Back button
    if st.button("← Back to Conversations", key=f"back_to_convs_{user_id}"):
        del st.session_state.dm_user_id
        del st.session_state.dm_username
        st.rerun()
    
    # Messages container
    messages_container = st.container()
    
    # Get direct messages
    messages = api_client.get_direct_messages(user_id)
    
    with messages_container:
        if not messages:
            st.info(f"No messages with @{username} yet. Start a conversation! 💬")
        else:
            # Display messages
            for message in reversed(messages):  # Show oldest first
                render_message(message, current_user_id)
    
    # Message input
    st.markdown("---")
    with st.form(f"send_dm_form_{user_id}", clear_on_submit=True):
        message_content = st.text_area("Type your message...", height=80)
        
        col1, col2 = st.columns([1, 4])
        with col1:
            send_button = st.form_submit_button("Send 📤", use_container_width=True)
        
        if send_button and message_content.strip():
            result = api_client.send_direct_message(user_id, message_content.strip())
            if result:
                st.rerun()
    
    # Auto-refresh for new messages
    if st.button("🔄 Refresh Messages", key=f"refresh_dm_{user_id}"):
        st.rerun()


def show_users_list(current_user_id: int):
    """Show list of users for starting conversations"""
    st.subheader("👥 Users")
    
    # Get users
    users = api_client.get_users()
    
    if not users:
        show_empty_state("No users found", "👥")
        return
    
    st.markdown("Click the message button to start a conversation with any user.")
    st.markdown("---")
    
    # Display users
    for user in users:
        render_user_card(user, show_message_button=True, current_user_id=current_user_id)
        st.markdown("---")
