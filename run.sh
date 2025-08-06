#!/bin/bash

# Echo MCP Dashboard Run Script

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting Echo MCP Dashboard...${NC}"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment not found. Creating one...${NC}"
    python3 -m venv .venv --prompt echo-mcp-dash
    echo -e "${GREEN}✅ Virtual environment created${NC}"
fi

# Activate virtual environment
echo -e "${YELLOW}🔄 Activating virtual environment...${NC}"
source .venv/bin/activate

# Check if dependencies are installed
if [ ! -f ".venv/installed" ] && [ ! -f ".venv/uv_installed" ]; then
    echo -e "${YELLOW}📦 Installing dependencies with uv...${NC}"
    
    # Try installing with uv in batches to handle network issues
    echo -e "${YELLOW}Installing core packages...${NC}"
    uv pip install requests pydantic python-dotenv websockets || exit 1
    
    echo -e "${YELLOW}Installing streamlit dependencies...${NC}"
    UV_HTTP_TIMEOUT=600 uv pip install --no-cache numpy pandas plotly || exit 1
    
    echo -e "${YELLOW}Installing streamlit...${NC}"
    UV_HTTP_TIMEOUT=600 uv pip install --no-deps streamlit || exit 1
    
    echo -e "${YELLOW}Installing remaining packages...${NC}"
    UV_HTTP_TIMEOUT=300 uv pip install pydantic-settings || exit 1
    
    if [ $? -eq 0 ]; then
        touch .venv/uv_installed
        echo -e "${GREEN}✅ Dependencies installed successfully with uv${NC}"
    else
        echo -e "${RED}❌ Failed to install dependencies${NC}"
        exit 1
    fi
fi

# Check if backend is running
echo -e "${YELLOW}🔍 Checking if Echo MCP backend is running...${NC}"
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ Backend is running${NC}"
else
    echo -e "${RED}⚠️  Backend not detected at http://localhost:8000${NC}"
    echo -e "${YELLOW}Please make sure the Echo MCP FastAPI backend is running${NC}"
fi

# Start Streamlit application
echo -e "${GREEN}🌟 Starting Streamlit dashboard...${NC}"
streamlit run main.py --server.port 8501 --server.address 0.0.0.0
