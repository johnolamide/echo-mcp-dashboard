import streamlit as st
from typing import List, Dict, Any, Optional
from datetime import datetime


def render_message(message: Dict[str, Any], current_user_id: Optional[int] = None):
    """Render a chat message"""
    user_id = message.get("user_id", message.get("sender_user_id"))
    is_own_message = current_user_id and user_id == current_user_id
    
    # Message content
    content = message.get("content", "")
    created_at = message.get("created_at", "")
    
    # Format timestamp
    if created_at:
        try:
            dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            timestamp = dt.strftime("%H:%M")
        except:
            timestamp = created_at
    else:
        timestamp = ""
    
    # Message alignment based on sender
    if is_own_message:
        col1, col2 = st.columns([1, 3])
        with col2:
            st.markdown(
                f"""
                <div style="background-color: #0084ff; color: white; padding: 10px; 
                           border-radius: 15px 15px 5px 15px; margin: 5px 0; text-align: left;">
                    <div style="font-size: 14px;">{content}</div>
                    <div style="font-size: 10px; opacity: 0.8; margin-top: 5px; text-align: right;">{timestamp}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        col1, col2 = st.columns([3, 1])
        with col1:
            # Show sender name for group messages
            sender_name = ""
            if "username" in message:
                sender_name = message["username"]
            elif "sender_username" in message:
                sender_name = message["sender_username"]
            
            st.markdown(
                f"""
                <div style="background-color: #f0f0f0; color: black; padding: 10px; 
                           border-radius: 15px 15px 15px 5px; margin: 5px 0; text-align: left;">
                    {f'<div style="font-size: 10px; font-weight: bold; margin-bottom: 3px; color: #666;">{sender_name}</div>' if sender_name else ''}
                    <div style="font-size: 14px;">{content}</div>
                    <div style="font-size: 10px; opacity: 0.6; margin-top: 5px;">{timestamp}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_user_card(user: Dict[str, Any], show_message_button: bool = False, current_user_id: Optional[int] = None):
    """Render a user card"""
    user_id = user.get("id") or user.get("user_id")
    username = user.get("username", "Unknown")
    full_name = f"{user.get('firstname', '')} {user.get('lastname', '')}".strip()
    email = user.get("email", "")
    
    # Don't show message button for current user
    if current_user_id and user_id == current_user_id:
        show_message_button = False
    
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            # User avatar placeholder
            st.markdown(
                f"""
                <div style="width: 50px; height: 50px; border-radius: 50%; 
                           background-color: #0084ff; display: flex; align-items: center; 
                           justify-content: center; color: white; font-weight: bold; font-size: 20px;">
                    {username[0].upper() if username else "U"}
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col2:
            st.markdown(f"**{full_name or username}**")
            if email:
                st.caption(email)
            st.caption(f"@{username}")
        
        with col3:
            if show_message_button and user_id:
                if st.button("💬", key=f"msg_{user_id}_{hash(username)}", help="Send message"):
                    # Set up direct message session
                    st.session_state.dm_user_id = user_id
                    st.session_state.dm_username = username
                    st.session_state.chat_tab_switch = "Direct Messages"
                    st.rerun()


def render_restaurant_card(restaurant: Dict[str, Any]):
    """Render a restaurant card"""
    name = restaurant.get("name", "Unknown Restaurant")
    cuisine_type = restaurant.get("cuisine_type", "")
    rating = restaurant.get("rating", 0)
    price_range = restaurant.get("price_range", "")
    delivery_time = restaurant.get("delivery_time", "")
    
    with st.container():
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.markdown(f"### {name}")
            if cuisine_type:
                st.caption(f"🍽️ {cuisine_type}")
        
        with col2:
            if rating:
                st.metric("⭐ Rating", f"{rating}/5")
            if price_range:
                st.caption(f"💰 {price_range}")
        
        with col3:
            if delivery_time:
                st.caption(f"🚚 {delivery_time}")
            if st.button("Order", key=f"order_{restaurant.get('id', name)}"):
                st.session_state.selected_restaurant = restaurant
                st.rerun()


def render_order_card(order: Dict[str, Any], order_type: str = "food"):
    """Render an order card (food or ride)"""
    order_id = order.get("id")
    status = order.get("status", "unknown")
    created_at = order.get("created_at", "")
    
    # Format timestamp
    if created_at:
        try:
            dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            date_str = dt.strftime("%Y-%m-%d %H:%M")
        except:
            date_str = created_at
    else:
        date_str = "Unknown"
    
    # Status color
    status_colors = {
        "pending": "🟡",
        "confirmed": "🔵", 
        "preparing": "🟠",
        "ready": "🟢",
        "delivered": "✅",
        "completed": "✅",
        "cancelled": "❌"
    }
    
    status_icon = status_colors.get(status, "⚪")
    
    with st.container():
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            if order_type == "food":
                restaurant_name = order.get("restaurant_name", "Unknown Restaurant")
                st.markdown(f"**{restaurant_name}**")
            else:  # ride
                pickup = order.get("pickup_address", "Unknown pickup")
                destination = order.get("destination_address", "Unknown destination")
                st.markdown(f"**{pickup}** → **{destination}**")
        
        with col2:
            total_amount = order.get("total_amount") or order.get("estimated_fare")
            if total_amount:
                st.metric("💰 Total", f"${total_amount:.2f}")
        
        with col3:
            st.markdown(f"{status_icon} **{status.title()}**")
            st.caption(date_str)


def render_chat_room_card(room: Dict[str, Any]):
    """Render a chat room card"""
    room_id = room.get("id")
    name = room.get("name", "Unknown Room")
    description = room.get("description", "")
    is_active = room.get("is_active", True)
    
    with st.container():
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"### 💬 {name}")
            if description:
                st.caption(description)
            if not is_active:
                st.caption("🔒 Inactive")
        
        with col2:
            if is_active and st.button("Join", key=f"join_{room_id}"):
                st.session_state.current_room_id = room_id
                st.session_state.current_room_name = name
                st.rerun()


def show_loading():
    """Show loading spinner"""
    return st.spinner("Loading...")


def show_empty_state(message: str, icon: str = "📭"):
    """Show empty state message"""
    st.markdown(
        f"""
        <div style="text-align: center; padding: 40px; color: #666;">
            <div style="font-size: 48px; margin-bottom: 16px;">{icon}</div>
            <div style="font-size: 18px;">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
