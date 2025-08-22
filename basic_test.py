#!/usr/bin/env python3
"""
Basic test to verify Python and our setup
"""

print("🚀 Basic MCP Testing Harness Test")
print("=" * 35)

# Test 1: Python is working
print("\n✅ Python is working!")

# Test 2: Check if we can import basic modules
try:
    import asyncio
    import json
    import logging
    import sys
    from pathlib import Path
    print("✅ Basic imports successful!")
except ImportError as e:
    print(f"❌ Basic import error: {e}")
    exit(1)

# Test 3: Check if our directories exist
try:
    src_path = Path("src")
    if src_path.exists():
        print("✅ src directory exists")
    else:
        print("❌ src directory not found")
        exit(1)
        
    core_path = src_path / "core"
    if core_path.exists():
        print("✅ core directory exists")
    else:
        print("❌ core directory not found")
        exit(1)
        
    server_file = core_path / "server.py"
    if server_file.exists():
        print("✅ server.py exists")
    else:
        print("❌ server.py not found")
        exit(1)
        
    testing_file = core_path / "testing.py"
    if testing_file.exists():
        print("✅ testing.py exists")
    else:
        print("❌ testing.py not found")
        exit(1)
        
except Exception as e:
    print(f"❌ File check error: {e}")
    exit(1)

# Test 4: Try to read our server file
try:
    with open("src/core/server.py", "r") as f:
        content = f.read()
        if "class MCPServer" in content:
            print("✅ MCPServer class found in server.py")
        else:
            print("❌ MCPServer class not found in server.py")
            
    with open("src/core/testing.py", "r") as f:
        content = f.read()
        if "class MCPServerTester" in content:
            print("✅ MCPServerTester class found in testing.py")
        else:
            print("❌ MCPServerTester class not found in testing.py")
            
except Exception as e:
    print(f"❌ File reading error: {e}")

print("\n🎉 Basic setup verification completed!")
print("\n📋 Summary:")
print("   ✅ Python is working")
print("   ✅ Basic imports successful")
print("   ✅ Project structure verified")
print("   ✅ Core files exist")
print("\n💡 Next steps:")
print("   1. Install dependencies: pip install pydantic-settings python-dotenv")
print("   2. Run the full test: python test_server.py")
print("   3. Start the server: python src/main.py") 