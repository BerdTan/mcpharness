#!/usr/bin/env python3
"""
Simple script to start the MCP Testing Harness server
"""

import asyncio
import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.server import MCPServer

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    """Start the MCP server."""
    print("🚀 Starting MCP Testing Harness Server")
    print("=" * 45)
    
    try:
        # Create server
        server = MCPServer(host="localhost", port=8000, debug=True)
        
        print(f"📡 Server will start on localhost:8000")
        print("🔄 Starting server...")
        
        # Start the server
        await server.start()
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1) 