import socket
import threading
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

clients = []

def handle_client(conn):
    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break
            for c in clients:
                if c != conn:
                    c.sendall(data)
        except:
            break
    if conn in clients:
        clients.remove(conn)
    conn.close()

def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('0.0.0.0', 8088))
    s.listen(10)
    while True:
        conn, addr = s.accept()
        clients.append(conn)
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

class TakServerApp(App):
    def build(self):
        self.running = False
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        self.lbl = Label(text="Server Stopped (Port 8088)", font_size='20sp')
        self.btn = Button(text="Start Server", font_size='22sp', size_hint=(1, 0.4))
        self.btn.bind(on_press=self.toggle)
        layout.add_widget(self.lbl)
        layout.add_widget(self.btn)
        return layout

    def toggle(self, instance):
        if not self.running:
            self.running = True
            threading.Thread(target=start_server, daemon=True).start()
            self.lbl.text = "Server Running on 8088"
            self.btn.text = "Active"
            self.btn.disabled = True

if __name__ == '__main__':
    TakServerApp().run()
  
