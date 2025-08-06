import streamlit as st
from typing import Dict, Any, List
from utils.auth import require_authentication, get_current_user
from services.api_client import api_client
from components.ui import render_restaurant_card, render_order_card, show_empty_state


def show_food_page():
    """Main food ordering page"""
    require_authentication()
    
    st.title("🍕 Food Ordering")
    st.markdown("Discover restaurants and order your favorite meals")
    
    # Food interface tabs
    tab1, tab2 = st.tabs(["🔍 Search Restaurants", "📋 My Orders"])
    
    with tab1:
        show_restaurant_search()
    
    with tab2:
        show_food_orders()


def show_restaurant_search():
    """Show restaurant search interface"""
    st.subheader("🔍 Search Restaurants")
    
    # Search filters
    with st.form("search_restaurants_form"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            query = st.text_input("Search restaurants, dishes...", placeholder="Pizza, Burger, etc.")
        
        with col2:
            cuisine_type = st.selectbox(
                "Cuisine Type",
                ["", "Italian", "American", "Chinese", "Mexican", "Indian", "Japanese", "Thai", "Mediterranean", "French"]
            )
        
        with col3:
            price_range = st.selectbox(
                "Price Range",
                ["", "$", "$$", "$$$", "$$$$"]
            )
        
        search_button = st.form_submit_button("🔍 Search", use_container_width=True)
    
    # Perform search
    if search_button or "restaurants_search_results" not in st.session_state:
        with st.spinner("Searching restaurants..."):
            restaurants = api_client.search_restaurants(
                query=query or "",
                cuisine_type=cuisine_type,
                price_range=price_range
            )
            st.session_state.restaurants_search_results = restaurants
    
    restaurants = st.session_state.get("restaurants_search_results", [])
    
    if not restaurants:
        show_empty_state("No restaurants found", "🍽️")
        st.info("Try adjusting your search criteria or check if the backend is running.")
        return
    
    st.markdown(f"**Found {len(restaurants)} restaurants**")
    st.markdown("---")
    
    # Display restaurants
    for restaurant in restaurants:
        render_restaurant_card(restaurant)
        st.markdown("---")
    
    # Check if a restaurant was selected for ordering
    if "selected_restaurant" in st.session_state:
        show_order_form(st.session_state.selected_restaurant)


def show_order_form(restaurant: Dict[str, Any]):
    """Show order form for selected restaurant"""
    restaurant_name = restaurant.get("name", "Unknown Restaurant")
    restaurant_id = restaurant.get("id", "")
    
    st.markdown("---")
    st.subheader(f"📝 Order from {restaurant_name}")
    
    if st.button("← Back to Search"):
        del st.session_state.selected_restaurant
        st.rerun()
    
    with st.form("create_order_form"):
        st.markdown("#### Order Details")
        
        # Sample menu items (in a real app, this would come from the restaurant's menu)
        st.markdown("**Menu Items** (Sample)")
        
        items = []
        
        # Item 1
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.write("🍕 Margherita Pizza")
            st.caption("Fresh mozzarella, tomato, basil")
        with col2:
            st.write("$18.99")
        with col3:
            qty1 = st.number_input("Qty", min_value=0, max_value=10, value=0, key="item1")
        
        if qty1 > 0:
            items.append({
                "name": "Margherita Pizza",
                "quantity": qty1,
                "price": 18.99,
                "customizations": ["Extra cheese"] if st.checkbox("Extra cheese (+$2)", key="extra_cheese") else []
            })
        
        # Item 2
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.write("🥤 Coca Cola")
            st.caption("Refreshing soft drink")
        with col2:
            st.write("$2.50")
        with col3:
            qty2 = st.number_input("Qty", min_value=0, max_value=10, value=0, key="item2")
        
        if qty2 > 0:
            items.append({
                "name": "Coca Cola",
                "quantity": qty2,
                "price": 2.50
            })
        
        # Item 3
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.write("🍝 Spaghetti Carbonara")
            st.caption("Pasta with bacon, eggs, and parmesan")
        with col2:
            st.write("$16.50")
        with col3:
            qty3 = st.number_input("Qty", min_value=0, max_value=10, value=0, key="item3")
        
        if qty3 > 0:
            items.append({
                "name": "Spaghetti Carbonara",
                "quantity": qty3,
                "price": 16.50
            })
        
        # Calculate total
        total = sum(item["price"] * item["quantity"] for item in items)
        if any(item.get("customizations") for item in items):
            total += 2  # Extra cheese fee
        
        st.markdown("---")
        st.markdown("#### Delivery Information")
        
        delivery_address = st.text_area("Delivery Address", height=80, placeholder="123 Main St, City, State ZIP")
        phone_number = st.text_input("Phone Number", placeholder="+1-555-123-4567")
        
        # Order summary
        if items:
            st.markdown("#### Order Summary")
            for item in items:
                customizations_text = ""
                if item.get("customizations"):
                    customizations_text = f" ({', '.join(item['customizations'])})"
                st.write(f"• {item['quantity']}x {item['name']}{customizations_text} - ${item['price'] * item['quantity']:.2f}")
            
            st.markdown(f"**Total: ${total:.2f}**")
        
        # Submit order
        submit_order = st.form_submit_button(
            f"🛒 Place Order (${total:.2f})" if items else "Please select items",
            use_container_width=True,
            disabled=not items or not delivery_address or not phone_number
        )
        
        if submit_order and items and delivery_address and phone_number:
            order_data = {
                "restaurant_id": restaurant_id,
                "restaurant_name": restaurant_name,
                "items": items,
                "total_amount": total,
                "delivery_address": delivery_address,
                "phone_number": phone_number
            }
            
            result = api_client.create_food_order(order_data)
            if result:
                st.success("🎉 Order placed successfully!")
                st.balloons()
                del st.session_state.selected_restaurant
                st.rerun()


def show_food_orders():
    """Show user's food orders"""
    st.subheader("📋 My Food Orders")
    
    # Get orders
    orders = api_client.get_food_orders()
    
    if not orders:
        show_empty_state("No orders found", "📋")
        st.info("Your food orders will appear here once you place them.")
        return
    
    st.markdown(f"**You have {len(orders)} orders**")
    st.markdown("---")
    
    # Display orders
    for order in orders:
        render_order_card(order, order_type="food")
        
        # Show order details in expandable section
        with st.expander(f"Order Details #{order.get('id')}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Items:**")
                items = order.get("items", [])
                for item in items:
                    st.write(f"• {item.get('quantity', 1)}x {item.get('name', 'Unknown Item')}")
                
                st.markdown("**Delivery Address:**")
                st.write(order.get("delivery_address", "Not provided"))
            
            with col2:
                st.markdown("**Order Status:**")
                status = order.get("status", "unknown")
                st.write(status.title())
                
                st.markdown("**Phone:**")
                st.write(order.get("phone_number", "Not provided"))
                
                st.markdown("**Total Amount:**")
                st.write(f"${order.get('total_amount', 0):.2f}")
        
        st.markdown("---")
