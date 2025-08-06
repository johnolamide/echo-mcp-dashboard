import streamlit as st
from typing import Dict, Any, List
from utils.auth import require_authentication, get_current_user
from services.api_client import api_client
from components.ui import render_order_card, show_empty_state


def show_rides_page():
    """Main ride booking page"""
    require_authentication()
    
    st.title("🚗 Ride Booking")
    st.markdown("Book rides and manage your transportation")
    
    # Rides interface tabs
    tab1, tab2 = st.tabs(["🚗 Book Ride", "📋 My Rides"])
    
    with tab1:
        show_ride_booking()
    
    with tab2:
        show_ride_bookings()


def show_ride_booking():
    """Show ride booking interface"""
    st.subheader("🚗 Book a Ride")
    
    # Step 1: Get fare estimate
    st.markdown("#### 📍 Trip Details")
    
    with st.form("fare_estimate_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Pickup Location**")
            pickup_address = st.text_input("Pickup Address", placeholder="123 Main St, City, State")
            pickup_lat = st.number_input("Pickup Latitude", value=40.7128, format="%.6f")
            pickup_lng = st.number_input("Pickup Longitude", value=-74.0060, format="%.6f")
        
        with col2:
            st.markdown("**Destination**")
            dest_address = st.text_input("Destination Address", placeholder="456 Oak Ave, City, State")
            dest_lat = st.number_input("Destination Latitude", value=40.7589, format="%.6f")
            dest_lng = st.number_input("Destination Longitude", value=-73.9851, format="%.6f")
        
        # Ride type selection
        ride_type = st.selectbox(
            "🚙 Ride Type",
            ["economy", "comfort", "premium", "shared"],
            format_func=lambda x: {
                "economy": "🚗 Economy - Affordable rides",
                "comfort": "🚙 Comfort - More space and comfort", 
                "premium": "🏎️ Premium - Luxury vehicles",
                "shared": "👥 Shared - Split the ride with others"
            }.get(x, x)
        )
        
        get_estimate_button = st.form_submit_button("💰 Get Fare Estimate", use_container_width=True)
        
        # Get fare estimate
        if get_estimate_button and pickup_address and dest_address:
            with st.spinner("Getting fare estimate..."):
                estimate = api_client.get_fare_estimate(
                    pickup_lat, pickup_lng, dest_lat, dest_lng, ride_type
                )
                
                if estimate:
                    st.session_state.fare_estimate = estimate
                    st.session_state.ride_details = {
                        "pickup_address": pickup_address,
                        "pickup_latitude": pickup_lat,
                        "pickup_longitude": pickup_lng,
                        "destination_address": dest_address,
                        "destination_latitude": dest_lat,
                        "destination_longitude": dest_lng,
                        "ride_type": ride_type
                    }
                    st.rerun()
    
    # Step 2: Show fare estimate and booking option
    if "fare_estimate" in st.session_state:
        estimate = st.session_state.fare_estimate
        ride_details = st.session_state.ride_details
        
        st.markdown("---")
        st.subheader("💰 Fare Estimate")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("💵 Estimated Fare", f"${estimate.get('estimated_fare', 0):.2f}")
        
        with col2:
            st.metric("⏱️ Duration", estimate.get('estimated_duration', 'N/A'))
        
        with col3:
            st.metric("📏 Distance", estimate.get('estimated_distance', 'N/A'))
        
        with col4:
            st.metric("🚙 Type", ride_details.get('ride_type', 'N/A').title())
        
        # Trip summary
        st.markdown("#### 📍 Trip Summary")
        st.write(f"**From:** {ride_details.get('pickup_address')}")
        st.write(f"**To:** {ride_details.get('destination_address')}")
        
        # Booking confirmation
        st.markdown("---")
        if st.button("🚗 Confirm Booking", type="primary", use_container_width=True):
            with st.spinner("Creating booking..."):
                booking_data = {
                    **ride_details,
                    "estimated_fare": estimate.get("estimated_fare")
                }
                
                result = api_client.create_ride_booking(booking_data)
                if result:
                    st.success("🎉 Ride booked successfully!")
                    st.balloons()
                    # Clear the estimate data
                    del st.session_state.fare_estimate
                    del st.session_state.ride_details
                    st.rerun()
        
        if st.button("❌ Cancel", use_container_width=True):
            del st.session_state.fare_estimate
            del st.session_state.ride_details
            st.rerun()


def show_ride_bookings():
    """Show user's ride bookings"""
    st.subheader("📋 My Ride Bookings")
    
    # Get bookings
    bookings = api_client.get_ride_bookings()
    
    if not bookings:
        show_empty_state("No ride bookings found", "🚗")
        st.info("Your ride bookings will appear here once you book them.")
        return
    
    st.markdown(f"**You have {len(bookings)} bookings**")
    st.markdown("---")
    
    # Display bookings
    for booking in bookings:
        render_order_card(booking, order_type="ride")
        
        # Show booking details in expandable section
        with st.expander(f"Booking Details #{booking.get('id')}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Trip Details:**")
                st.write(f"**From:** {booking.get('pickup_address', 'Not provided')}")
                st.write(f"**To:** {booking.get('destination_address', 'Not provided')}")
                st.write(f"**Ride Type:** {booking.get('ride_type', 'unknown').title()}")
                
                st.markdown("**Coordinates:**")
                st.write(f"Pickup: {booking.get('pickup_latitude', 0):.4f}, {booking.get('pickup_longitude', 0):.4f}")
                st.write(f"Destination: {booking.get('destination_latitude', 0):.4f}, {booking.get('destination_longitude', 0):.4f}")
            
            with col2:
                st.markdown("**Booking Status:**")
                status = booking.get("status", "unknown")
                st.write(status.title())
                
                st.markdown("**Fare Information:**")
                estimated_fare = booking.get("estimated_fare", 0)
                actual_fare = booking.get("actual_fare")
                st.write(f"Estimated: ${estimated_fare:.2f}")
                if actual_fare:
                    st.write(f"Actual: ${actual_fare:.2f}")
                
                st.markdown("**Timing:**")
                created_at = booking.get("created_at", "")
                if created_at:
                    st.write(f"Booked: {created_at}")
                
                pickup_time = booking.get("pickup_time")
                if pickup_time:
                    st.write(f"Pickup: {pickup_time}")
                
                drop_off_time = booking.get("drop_off_time")
                if drop_off_time:
                    st.write(f"Drop-off: {drop_off_time}")
        
        st.markdown("---")


def show_ride_map_placeholder():
    """Show placeholder for ride map (could be implemented with folium or similar)"""
    st.info("🗺️ Map integration coming soon - showing pickup and destination locations")
    
    # This is where you could integrate a map library like folium
    # For now, just show a placeholder
    st.markdown("""
    **Map would show:**
    - 📍 Pickup location marker
    - 🏁 Destination location marker  
    - 🛣️ Suggested route
    - 🚗 Available drivers nearby (for real-time bookings)
    """)
