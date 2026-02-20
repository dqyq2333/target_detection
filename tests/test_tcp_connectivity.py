import sys
import socket
import json
import time
import subprocess
import os

def start_server():
    # Use the headless server runner from the tests directory
    server_script = os.path.join(os.path.dirname(__file__), 'headless_server.py')
    server_script = os.path.abspath(server_script)
    print(f"Starting server runner: {server_script}")
    
    cmd = [sys.executable, server_script]
    
    # Start server process
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        cwd=os.path.dirname(server_script)  # Run from tests dir so imports work relatively?
        # Actually our script handles sys.path, but let's be safe.
    )
    return process

def run_client():
    host = '127.0.0.1'
    port = 8888
    
    print(f"Connecting to {host}:{port}...")
    
    for i in range(10):  # Retry for 10 seconds
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect((host, port))
            print("Connected!")
            
            # Prepare data
            data = {
                'object': [{'class_id': 0, 'class_name': 'person', 'class_num': 1}],
                'object_cls_num': 1,
                'boxes': [{'class_id': 0, 'class_name': 'person', 'x': 0.5, 'y': 0.5, 'w': 0.1, 'h': 0.2}],
                'boxes_num': 1
            }
            json_str = json.dumps(data)
            # Add newline delimiter as expected by server logic
            message = (json_str + '\n').encode('utf-8')
            
            print(f"Sending: {message}")
            client.sendall(message)
            client.close()
            return True
        except ConnectionRefusedError:
            print(f"Connection refused, retrying ({i+1}/10)...")
            time.sleep(1)
        except Exception as e:
            print(f"Connection error: {e}")
            time.sleep(1)
    
    print("Failed to connect after 10 attempts.")
    return False

if __name__ == "__main__":
    print("Test: TCP Connectivity Check (Headless)")
    
    server_proc = start_server()
    
    try:
        # Give server time to initialize and start listening
        time.sleep(3)
        
        # Check if server died early
        if server_proc.poll() is not None:
            print("Server process exited prematurely.")
            stdout, stderr = server_proc.communicate()
            print("SERVER STDOUT:\n", stdout)
            print("SERVER STDERR:\n", stderr)
            sys.exit(1)
            
        success = run_client()
        
        # Wait a bit for server to process and print (captured in stdout)
        time.sleep(2)
        
        if success:
            print("Client test passed.")
        else:
            print("Client test failed.")
            
    finally:
        if server_proc.poll() is None:
            server_proc.terminate()
            try:
                server_proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                server_proc.kill()
        
        stdout, stderr = server_proc.communicate()
        print("=== SERVER LOGS ===")
        print("STDOUT:\n", stdout)
        print("STDERR:\n", stderr)
