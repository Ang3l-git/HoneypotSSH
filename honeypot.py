import socket
import datetime

def start_honeypot(host='0.0.0.0', port=2222):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((host, port))
    sock.listen(5)
    
    print(f"[*] Honeypot listening on {host}:{port}...")
    
    while True:
        client, addr = sock.accept()
        ip = addr[0]
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"[+] Connection from {ip} at {timestamp}")
        
        with open("honeypot_logs.txt", "a") as log_file:
            log_file.write(f"[{timestamp}] Connection from {ip}\n")
            
        try:
            client.send(b"SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.1\r\n")
            data = client.recv(1024)
            if data:
                with open("honeypot_logs.txt", "a") as log_file:
                    log_file.write(f"    Data received: {data.decode('utf-8', errors='ignore').strip()}\n")
        except Exception as e:
            pass
        finally:
            client.close()

if __name__ == "__main__":
    start_honeypot()
