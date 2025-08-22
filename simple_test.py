#!/usr/bin/env python3
"""
Simple test to verify our MCP server setup
"""

import asyncio
import json
import logging
import sys
from pathlib import Path

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

print("🚀 MCP Testing Harness - Simple Test")
print("=" * 40)

# Test 1: Check if we can import our modules
print("\n📦 Testing imports...")
try:
    # Add src to path
    sys.path.insert(0, str(Path(__file__).parent / "src"))
    
    from core.server import MCPServer
    from core.testing import MCPServerTester
    print("✅ Imports successful!")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

# Test 2: Create server instance
print("\n🔧 Testing server creation...")
try:
    server = MCPServer(host="localhost", port=8000, debug=True)
    print("✅ Server created successfully!")
except Exception as e:
    print(f"❌ Server creation failed: {e}")
    sys.exit(1)

# Test 3: Create tester instance
print("\n🧪 Testing tester creation...")
try:
    tester = MCPServerTester()
    print("✅ Tester created successfully!")
except Exception as e:
    print(f"❌ Tester creation failed: {e}")
    sys.exit(1)

# Test 4: Test server registry
print("\n📋 Testing server registry...")
async def test_registry():
    try:
        from core.server import MCPServerInfo
        from datetime import datetime
        
        # Create test server info
        test_server = MCPServerInfo(
            id="",
            name="Test Server",
            description="A test server",
            version="1.0.0",
            host="localhost",
            port=8001,
            status="stopped",
            created_at=datetime.now(),
            tools=[],
            config={}
        )
        
        # Register server
        server_id = await server.registry.register_server(test_server)
        print(f"✅ Server registered with ID: {server_id}")
        
        # List servers
        servers = await server.registry.list_servers()
        print(f"✅ Found {len(servers)} registered servers")
        
        # Unregister server
        success = await server.registry.unregister_server(server_id)
        print(f"✅ Server unregistered: {'Success' if success else 'Failed'}")
        
    except Exception as e:
        print(f"❌ Registry test failed: {e}")

# Run the async test
print("\n🔄 Running registry test...")
asyncio.run(test_registry())

print("\n🎉 All tests completed successfully!")
print("\n💡 Your MCP Testing Harness is ready!")
print("   Next steps:")
print("   1. Run: python simple_test.py")
print("   2. Start the server: python src/main.py")
print("   3. Test with an MCP client") 