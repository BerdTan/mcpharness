#!/usr/bin/env python3
"""
Restart MCP Server Script
Stops existing servers and starts the enhanced MCP harness
"""

import os
import sys
import subprocess
import time
import signal
from pathlib import Path

def find_and_kill_processes():
    """Find and kill Python processes that might be running our servers."""
    print("🔍 Looking for running MCP server processes...")
    
    try:
        # Find Python processes that might be our servers
        result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
        
        if result.returncode == 0:
            lines = result.stdout.split('\n')
            python_processes = []
            
            for line in lines:
                if '8000' in line or '3001' in line or '3002' in line or '3003' in line:
                    print(f"📍 Found process using port: {line.strip()}")
                    # Extract PID from the last column
                    parts = line.strip().split()
                    if len(parts) > 4:
                        try:
                            pid = int(parts[-1])
                            python_processes.append(pid)
                        except ValueError:
                            pass
            
            # Kill the processes
            for pid in python_processes:
                try:
                    print(f"🛑 Stopping process {pid}...")
                    os.kill(pid, signal.SIGTERM)
                    time.sleep(1)
                except ProcessLookupError:
                    print(f"⚠️  Process {pid} already stopped")
                except PermissionError:
                    print(f"⚠️  No permission to stop process {pid}")
                    
        print("✅ Process cleanup completed")
        
    except FileNotFoundError:
        print("⚠️  netstat not available, trying alternative method...")
        # Alternative: try to kill common Python processes
        try:
            subprocess.run(['taskkill', '/f', '/im', 'python.exe'], 
                         capture_output=True, text=True)
            subprocess.run(['taskkill', '/f', '/im', 'py.exe'], 
                         capture_output=True, text=True)
            print("✅ Alternative cleanup completed")
        except FileNotFoundError:
            print("⚠️  taskkill not available")

def start_enhanced_harness():
    """Start the enhanced MCP harness."""
    print("\n🚀 Starting Enhanced MCP Harness...")
    print("=" * 40)
    
    try:
        # Start the enhanced harness
        subprocess.Popen([sys.executable, 'enhanced_mcp_harness.py'])
        print("✅ Enhanced MCP Harness started on localhost:8000")
        
        # Wait a moment for server to start
        time.sleep(2)
        
        # Start the enhanced web interface
        print("\n🌐 Starting Enhanced Web Interface...")
        subprocess.Popen([sys.executable, 'enhanced_web_interface.py'])
        print("✅ Enhanced Web Interface started on localhost:3003")
        
        print("\n🎉 All servers started successfully!")
        print("\n📋 Available URLs:")
        print("   • Enhanced Web Interface: http://localhost:3003")
        print("   • MCP Server: localhost:8000")
        print("\n💡 You can now:")
        print("   • Open http://localhost:3003 in your browser")
        print("   • Test with: py -3 test_client.py")
        print("   • Use any MCP client to connect to localhost:8000")
        
    except Exception as e:
        print(f"❌ Error starting servers: {e}")

def main():
    """Main function to restart servers."""
    print("🔄 MCP Server Restart Script")
    print("=" * 30)
    
    # Step 1: Stop existing processes
    print("\n1️⃣ Stopping existing servers...")
    find_and_kill_processes()
    
    # Step 2: Wait a moment
    print("\n2️⃣ Waiting for cleanup...")
    time.sleep(3)
    
    # Step 3: Start enhanced harness
    print("\n3️⃣ Starting enhanced servers...")
    start_enhanced_harness()
    
    print("\n✅ Restart completed!")
    print("🛑 Press Ctrl+C in the server windows to stop them")

if __name__ == "__main__":
    main() 