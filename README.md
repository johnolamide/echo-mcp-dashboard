# Echo MCP Dashboard

A Streamlit dashboard application that provides a modern web interface for the Echo MCP FastAPI backend.

## Features

- 🔐 User authentication and session management
- 💬 Real-time chat interface with group rooms and direct messaging
- 🍕 Food ordering system with restaurant search
- 🚗 Ride booking with fare estimation
- 📊 Modern and responsive UI using Streamlit

## Project Structure

```
echo-mcp-dashboard/
├── main.py                     # Streamlit app entry point
├── pages/                      # Streamlit pages
├── services/                   # API service layer
├── components/                 # Reusable UI components
├── utils/                      # Utility functions
├── config/                     # Configuration
└── requirements.txt            # Python dependencies
```

## Setup

1. Create virtual environment:
```bash
uv venv .venv --prompt echo-mcp-dash
source .venv/bin/activate
```

2. Install dependencies:
```bash
uv pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run main.py
```

## Backend Requirements

This dashboard requires the Echo MCP FastAPI backend to be running. The backend should be available at `http://localhost:8000` by default.

Refer to the Echo MCP project documentation for backend setup instructions.
