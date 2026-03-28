import threading
import time

print_lock = threading.Lock()

class Toaster:
    def __init__(self):
        self.running = False
        self.elapsed = 0
        self.thread = None

    def start(self):
        if self.running:
            with print_lock:
                print("Toaster is already running!")
            return

        self.running = True
        self.elapsed = 0
        self.thread = threading.Thread(target=self._toast, daemon=True)
        self.thread.start()

    def _toast(self):
        with print_lock:
            print("Toaster: Toasting started!")

        while self.elapsed < 45 and self.running:
            time.sleep(1)
            self.elapsed += 1
            self._show_progress()

        if self.running and self.elapsed >= 45:
            with print_lock:
                print("\nToaster: Toast Ready!")
        elif not self.running:
            with print_lock:
                print("\nToaster: Cancelled!")

        self.running = False

    def _show_progress(self):
        percent = int((self.elapsed / 45) * 100)
        circle = "⏳" * (percent // 5)
        with print_lock:
            print(f"\rToaster: {circle} {percent}% ", end="")

    def cancel(self):
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join()
        else:
            with print_lock:
                print("Toaster is not running.")

    def status(self):
        with print_lock:
            state = "Running" if self.running else "Stopped"
            percent = int((self.elapsed / 45) * 100)
            print(f"Toaster: {state}, Progress: {percent}%")
