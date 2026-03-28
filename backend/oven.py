import threading
import time

print_lock = threading.Lock()

class Oven:
    MAX_TEMP = 300
    MIN_TEMP = 0

    def __init__(self):
        self.running = False
        self.current_temp = 0
        self.target_temp = 0
        self.mode = "OFF"
        self.thread = None

    def start(self, target, mode):
        if self.running:
            with print_lock:
                print("Oven is already running!")
            return

        # Clamp temperature to limits
        target = max(self.MIN_TEMP, min(self.MAX_TEMP, target))
        self.target_temp = target
        self.mode = mode.upper()
        self.running = True
        self.thread = threading.Thread(target=self._heat, daemon=True)
        self.thread.start()

    def _heat(self):
        with print_lock:
            print(f"Oven: Heating started in {self.mode} mode to {self.target_temp}°C")

        while self.running and self.current_temp < self.target_temp:
            if self.mode == "BAKE":
                self.current_temp += 2
            elif self.mode == "GRILL":
                self.current_temp += 3
            elif self.mode == "BOTH":
                self.current_temp += 5

            if self.current_temp > self.target_temp:
                self.current_temp = self.target_temp

            self._show_progress()
            time.sleep(1)

        if self.running:
            with print_lock:
                print("\nOven: Target temperature reached!")

        self.running = False
        self.current_temp = 0

    def _show_progress(self):
        percent = int((self.current_temp / self.target_temp) * 100) if self.target_temp else 0
        percent = min(percent, 100)
        circle = "🔥" * (percent // 5)
        with print_lock:
            print(f"\rOven: {circle} {self.current_temp}°C", end="")

    def stop(self):
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join()
            with print_lock:
                print("\nOven: Stopped!")
        else:
            with print_lock:
                print("Oven is not running.")

    def status(self):
        with print_lock:
            state = "Running" if self.running else "Stopped"
            print(f"Oven: {state}, Current Temp: {self.current_temp}°C, Target Temp: {self.target_temp}°C, Mode: {self.mode}")
