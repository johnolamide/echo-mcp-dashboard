import requests
import streamlit as st
from typing import Optional, Dict, Any, List
from config.settings import settings


class APIClient:
    """Client for communicating with the Echo MCP FastAPI backend"""
    
    def __init__(self):
        self.base_url = settings.API_BASE_URL
        self.session = requests.Session()
    
    def _get_headers(self, include_auth: bool = True) -> Dict[str, str]:
        """Get request headers with optional authentication"""
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        if include_auth and "access_token" in st.session_state:
            headers["Authorization"] = f"Bearer {st.session_state.access_token}"
        
        return headers
    
    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """Handle API response and extract data"""
        try:
            if response.status_code == 401:
                # Clear invalid session
                if "access_token" in st.session_state:
                    del st.session_state.access_token
                if "user_data" in st.session_state:
                    del st.session_state.user_data
                st.error("Session expired. Please login again.")
                st.rerun()
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            st.error(f"API Error: {str(e)}")
            return {}
    
    # Authentication endpoints
    def login(self, email: str) -> Optional[Dict[str, Any]]:
        """Login with email"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/auth/login",
                json={"email": email},
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Login failed: {str(e)}")
            return None
    
    def logout(self) -> bool:
        """Logout current user"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/auth/logout",
                headers=self._get_headers()
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """Get current authenticated user info"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/auth/me",
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception:
            return None
    
    # User endpoints
    def register_user(self, user_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Register a new user"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/users/register",
                json=user_data,
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Registration failed: {str(e)}")
            return None
    
    def get_users(self, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        """Get all users"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/users/",
                params={"skip": skip, "limit": limit},
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    # Chat endpoints
    def create_chat_room(self, name: str, description: str = "") -> Optional[Dict[str, Any]]:
        """Create a new chat room"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/chat/rooms",
                json={"name": name, "description": description},
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to create chat room: {str(e)}")
            return None
    
    def get_chat_rooms(self) -> List[Dict[str, Any]]:
        """Get all chat rooms"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/chat/rooms",
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    def get_chat_messages(self, room_id: int, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        """Get messages from a chat room"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/chat/rooms/{room_id}/messages",
                params={"skip": skip, "limit": limit},
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    def send_chat_message(self, room_id: int, content: str, message_type: str = "text") -> Optional[Dict[str, Any]]:
        """Send a message to a chat room"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/chat/rooms/{room_id}/messages",
                json={
                    "room_id": room_id,
                    "content": content,
                    "message_type": message_type,
                    "message_metadata": {}
                },
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to send message: {str(e)}")
            return None
    
    def send_direct_message(self, recipient_user_id: int, content: str) -> Optional[Dict[str, Any]]:
        """Send a direct message"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/chat/direct/send",
                json={
                    "recipient_user_id": recipient_user_id,
                    "content": content,
                    "message_type": "text",
                    "message_metadata": {}
                },
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to send direct message: {str(e)}")
            return None
    
    def get_conversations(self) -> List[Dict[str, Any]]:
        """Get user conversations"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/chat/conversations",
                headers=self._get_headers()
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    def get_direct_messages(self, user_id: int, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        """Get direct messages with a user"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/chat/direct/{user_id}/messages",
                params={"skip": skip, "limit": limit},
                headers=self._get_headers()
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    # Food endpoints
    def search_restaurants(self, query: str = "", cuisine_type: str = "", price_range: str = "") -> List[Dict[str, Any]]:
        """Search restaurants"""
        try:
            search_data = {"query": query}
            if cuisine_type:
                search_data["cuisine_type"] = cuisine_type
            if price_range:
                search_data["price_range"] = price_range
            
            response = self.session.post(
                f"{self.base_url}/api/v1/food/search-restaurants",
                json=search_data,
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    def create_food_order(self, order_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Create a food order"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/food/orders",
                json=order_data,
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to create order: {str(e)}")
            return None
    
    def get_food_orders(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        """Get user's food orders"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/food/orders",
                params={"skip": skip, "limit": limit},
                headers=self._get_headers()
            )
            return self._handle_response(response) or []
        except Exception:
            return []
    
    # Ride endpoints
    def get_fare_estimate(self, pickup_lat: float, pickup_lng: float, 
                         dest_lat: float, dest_lng: float, ride_type: str = "economy") -> Optional[Dict[str, Any]]:
        """Get fare estimate for a ride"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/ride/fare-estimate",
                json={
                    "pickup_latitude": pickup_lat,
                    "pickup_longitude": pickup_lng,
                    "destination_latitude": dest_lat,
                    "destination_longitude": dest_lng,
                    "ride_type": ride_type
                },
                headers=self._get_headers(include_auth=False)
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to get fare estimate: {str(e)}")
            return None
    
    def create_ride_booking(self, booking_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Create a ride booking"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/v1/ride/bookings",
                json=booking_data,
                headers=self._get_headers()
            )
            return self._handle_response(response)
        except Exception as e:
            st.error(f"Failed to create booking: {str(e)}")
            return None
    
    def get_ride_bookings(self, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        """Get user's ride bookings"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/v1/ride/bookings",
                params={"skip": skip, "limit": limit},
                headers=self._get_headers()
            )
            return self._handle_response(response) or []
        except Exception:
            return []


# Global API client instance
api_client = APIClient()
