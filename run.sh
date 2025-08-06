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
if [ ! -f ".venv/installed" ]; then
    echo -e "${YELLOW}📦 Installing dependencies...${NC}"
    pip install -r requirements.txt
    if [ $? -eq 0 ]; then
        touch .venv/installed
        echo -e "${GREEN}✅ Dependencies installed successfully${NC}"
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
