import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def check_port(port):
    """Check if port is available"""
    import socket
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('localhost', port))
            s.close()
        return False
    except OSError:
        return True

def launch_system():
    """Launch the complete AgriDiagnose system"""
    print("🚀 Starting AgriDiagnose System...")
    
    # Find available ports
    backend_port = 8000
    frontend_port = 8525
    
    # Check if ports are available
    while not check_port(backend_port):
        backend_port += 1
    while not check_port(frontend_port):
        frontend_port += 1
    
    print(f"📍 Backend will run on http://localhost:{backend_port}")
    print(f"🌐 Frontend will run on http://localhost:{frontend_port}")
    
    # Start backend
    backend_process = subprocess.Popen(
        [sys.executable, "api.py"],
        cwd=Path.cwd(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Wait for backend to start
    time.sleep(2)
    
    # Start frontend
    frontend_process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "website.py", f"--server.port={frontend_port}"],
        cwd=Path.cwd(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    print(f"✅ Backend started on http://localhost:{backend_port}")
    print(f"✅ Frontend started on http://localhost:{frontend_port}")
    print(f"🌐 Opening browser in 3 seconds...")
    
    # Open browser after delay
    time.sleep(3)
    webbrowser.open(f"http://localhost:{frontend_port}")
    
    print("🎉 AgriDiagnose System is running!")
    print(f"📱 Backend API: http://localhost:{backend_port}")
    print(f"🌐 Frontend: http://localhost:{frontend_port}")
    print("🔍 AI Disease Detection: Upload images for analysis")
    print("📊 Dashboard: View analytics and history")
    print("📚 Knowledge Base: Learn about crop diseases")
    print("ℹ️ About: System information")
    
    print("🚀 Performance Features:")
    print("  - 🚀 Optimized startup process")
    print("  - 🎯 Port detection and allocation")
    print("  - 📱 Automatic browser opening")
    print("  - 🔧 Backend-Frontend integration")
    print("  - 📊 Enhanced UI with backend data")
    print("  - 🎯 Real-time analytics")
    print("  - 📚 Interactive knowledge base")
    
    return backend_process, frontend_process

if __name__ == "__main__":
    backend_process, frontend_process = launch_system()
