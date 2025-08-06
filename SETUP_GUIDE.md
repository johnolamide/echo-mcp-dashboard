# Echo MCP Dashboard - Setup & Usage Guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ installed
- Echo MCP FastAPI backend running on `http://localhost:8000`
- Modern web browser

### Installation

1. **Clone and Navigate**
   ```bash
   cd /Users/johnalokan/Documents/qkiu/Hackathon/echo-mcp-dashboard
   ```

2. **Run the Setup Script**
   ```bash
   ./run.sh
   ```
   
   This script will:
   - Create a virtual environment
   - Install all dependencies
   - Check backend connectivity
   - Start the Streamlit dashboard

3. **Manual Setup** (if script fails)
   ```bash
   # Create virtual environment
   python3 -m venv .venv --prompt echo-mcp-dash
   
   # Activate environment
   source .venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Start the application
   streamlit run main.py
   ```

### Access the Dashboard
Open your browser and navigate to: `http://localhost:8501`

## 🏗️ Project Architecture

```
echo-mcp-dashboard/
├── main.py                    # Main Streamlit application
├── config/
│   ├── settings.py           # Configuration management
├── services/
│   ├── api_client.py         # FastAPI backend communication
├── utils/
│   ├── auth.py               # Authentication utilities
├── components/
│   ├── ui.py                 # Reusable UI components
├── pages/
│   ├── chat.py               # Chat functionality
│   ├── food.py               # Food ordering
│   ├── rides.py              # Ride booking
│   └── profile.py            # User profile
├── requirements.txt          # Dependencies
├── run.sh                    # Setup and run script
└── README.md                 # Project documentation
```

## 🎯 Features Overview

### 🔐 Authentication System
- **User Registration**: Create new accounts with username, email, name
- **Email Login**: Simple email-based authentication
- **Session Management**: Secure session handling with automatic logout
- **Profile Management**: View and manage user information

### 💬 Real-time Chat System
- **Group Chat Rooms**: Create and join public chat rooms
- **Direct Messaging**: Private one-on-one conversations
- **User Discovery**: Browse and message other platform users
- **Message History**: Persistent message storage and retrieval
- **Real-time Updates**: Live message updates (manual refresh)

### 🍕 Food Ordering System
- **Restaurant Search**: Find restaurants by cuisine, price, location
- **Menu Browsing**: View restaurant menus and item details
- **Order Placement**: Add items to cart and place orders
- **Order History**: Track current and past food orders
- **Order Status**: Monitor order progress from placement to delivery

### 🚗 Ride Booking System
- **Fare Estimation**: Get ride cost estimates before booking
- **Multiple Ride Types**: Economy, Comfort, Premium, Shared options
- **Location Input**: Specify pickup and destination addresses
- **Booking Management**: View and manage ride bookings
- **Trip History**: Access past ride records

### 👤 User Profile & Settings
- **Profile Information**: View and edit personal details
- **App Preferences**: Customize theme, notifications, privacy
- **Activity Summary**: Track usage statistics and history
- **Data Export**: Export personal data and history

## 🔧 Configuration

### Environment Variables
Create a `.env` file (use `.env.example` as template):

```env
# API Configuration
API_BASE_URL=http://localhost:8000
WS_BASE_URL=ws://localhost:8000

# App Configuration  
APP_NAME=Echo MCP Dashboard
DEBUG=false
SESSION_TIMEOUT=1800
```

### Backend URL Configuration
To change the backend URL from localhost:

1. **Edit `config/settings.py`**:
   ```python
   API_BASE_URL: str = "https://your-custom-domain.com"
   ```

2. **Or set environment variable**:
   ```bash
   export API_BASE_URL=https://your-custom-domain.com
   ```

## 🎨 User Interface Components

### Navigation
- **Sidebar Navigation**: Easy access to all features
- **User Welcome**: Display current user information
- **Quick Actions**: Fast access to common tasks

### Dashboard Pages
1. **Dashboard**: Overview with metrics and quick actions
2. **Chat**: Real-time messaging interface
3. **Food**: Restaurant search and ordering
4. **Rides**: Ride booking and management
5. **Profile**: User settings and information

### Interactive Elements
- **Forms**: User-friendly input forms with validation
- **Cards**: Information display with actions
- **Modals**: Expandable details and confirmations
- **Real-time Updates**: Live data refreshing
- **Responsive Design**: Mobile and desktop friendly

## 🔌 API Integration

### Authentication Flow
1. User submits email for login
2. Backend validates and returns access token
3. Token stored in Streamlit session state
4. Token included in all subsequent API requests
5. Automatic logout on token expiry

### Data Flow
```
Streamlit UI → API Client → FastAPI Backend → Database
             ←           ←                  ←
```

### Error Handling
- **Network Errors**: Graceful handling with user feedback
- **Authentication Errors**: Automatic session cleanup
- **Validation Errors**: Clear user guidance
- **Backend Unavailable**: Informative error messages

## 🚨 Troubleshooting

### Common Issues

**1. Dependencies Installation Failed**
```bash
# Try using system pip
python -m pip install -r requirements.txt

# Or install packages individually
pip install streamlit requests websockets pydantic python-dotenv
```

**2. Backend Connection Failed**
- Ensure Echo MCP FastAPI backend is running on `http://localhost:8000`
- Check the `/health` endpoint: `curl http://localhost:8000/health`
- Verify no firewall blocking port 8000

**3. Import Errors**
```bash
# Ensure you're in the project directory
cd /Users/johnalokan/Documents/qkiu/Hackathon/echo-mcp-dashboard

# Activate virtual environment
source .venv/bin/activate

# Reinstall requirements
pip install -r requirements.txt
```

**4. Streamlit Port Conflict**
```bash
# Run on different port
streamlit run main.py --server.port 8502
```

### Debug Mode
Enable debug logging in `config/settings.py`:
```python
DEBUG: bool = True
```

## 🔄 Development Workflow

### Git Branches
- **main**: Production-ready code with README only
- **dev**: Development branch with full implementation

### Adding New Features
1. Create feature branch from `dev`
2. Implement feature in appropriate module
3. Test integration with backend
4. Submit pull request to `dev`

### Code Structure
- **Modular Design**: Separate concerns into different files
- **Component Reuse**: Shared UI components in `components/`
- **Service Layer**: API communication abstracted in `services/`
- **Configuration**: Centralized settings management

## 📱 Mobile Support

The dashboard is designed to work on mobile devices:
- **Responsive Layout**: Adapts to screen size
- **Touch-Friendly**: Large buttons and touch targets  
- **Mobile Navigation**: Collapsible sidebar
- **Optimized Forms**: Mobile-friendly input fields

## 🔒 Security Considerations

- **Session Management**: Secure token handling
- **API Communication**: HTTPS support ready
- **Input Validation**: Frontend validation before API calls
- **Error Messages**: Safe error display without sensitive data
- **Auto-logout**: Automatic session cleanup on errors

## 🎯 Next Steps

### Potential Enhancements
1. **WebSocket Integration**: Real-time chat updates
2. **Push Notifications**: Browser notifications for messages
3. **File Upload**: Avatar and document upload
4. **Advanced Search**: Filters and sorting options
5. **Dark Mode**: Theme switching capability
6. **Offline Support**: Cache data for offline access
7. **Performance**: Lazy loading and pagination
8. **Analytics**: User behavior tracking

### Production Deployment
1. **Environment Setup**: Production configuration
2. **HTTPS**: SSL certificate setup
3. **Domain**: Custom domain configuration
4. **Monitoring**: Error tracking and performance monitoring
5. **Backup**: User data backup strategy

---

For support or questions, please refer to the main README.md or contact the development team.
