import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

# ===== SERVER =====
def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break

                pesan = data.decode()
                print(f"[SERVER] Diterima: {pesan}")

                if pesan.lower() == "exit":
                    print("[SERVER] Client keluar...")
                    break

                # auto reply (biar tidak bentrok input)
                balasan = "Pesan diterima dari server!"
                conn.sendall(balasan.encode())

# ===== CLIENT =====
def run_client():
    
    time.sleep(1)  # tunggu server siap
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        while True:
            pesan = input("[CLIENT] Kirim: ")
            s.sendall(pesan.encode())

            if pesan.lower() == "exit":
                print("[CLIENT] Keluar...")
                break

            data = s.recv(1024)
            print(f"[CLIENT] Diterima: {data.decode()}")

# ===== MAIN =====
if __name__ == "__main__":
    server_thread = threading.Thread(target=run_server)
    server_thread.start()

    run_client()