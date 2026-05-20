from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode
import threading
import time

mouse = Controller()

# Input kecepatan klik
cps = float(input("Masukkan kecepatan klik (klik per detik): "))
delay = 1 / cps

# Tombol kontrol
start_key = KeyCode(char='a')  # mulai
stop_key = KeyCode(char='s')   # stop

clicking = False

def clicker():
    global clicking
    while True:
        if clicking:
            mouse.click(Button.left, 1)
            time.sleep(delay)
        else:
            time.sleep(0.05)

def on_press(key):
    global clicking
    if key == start_key:
        clicking = True
        print("Autoclicker START")
    elif key == stop_key:
        clicking = False
        print("Autoclicker STOP")

# Thread klik
thread = threading.Thread(target=clicker)
thread.daemon = True
thread.start()

# Listener keyboard
with Listener(on_press=on_press) as listener:
    listener.join()
