from toaster import Toaster
from oven import Oven
import threading

input_lock = threading.Lock()

def main():
    toaster = Toaster()
    oven = Oven()

    while True:
        with input_lock:
            print("\n=== Kitchen Terminal Simulation ===")
            print("1. Start Toaster")
            print("2. Cancel Toaster")
            print("3. Start Oven")
            print("4. Stop Oven")
            print("5. Emergency Shutdown")
            print("6. Status")
            print("7. Exit")
            choice = input("Enter choice: ")

        if choice == "1":
            toaster.start()
        elif choice == "2":
            toaster.cancel()
        elif choice == "3":
            with input_lock:
                try:
                    target = int(input(f"Enter target temperature (0-{Oven.MAX_TEMP}°C): "))
                    mode = input("Enter mode (BAKE, GRILL, BOTH): ").upper()
                except ValueError:
                    print("Invalid input!")
                    continue
            oven.start(target, mode)
        elif choice == "4":
            oven.stop()
        elif choice == "5":
            toaster.cancel()
            oven.stop()
            with input_lock:
                print("Emergency Shutdown: All appliances stopped!")
        elif choice == "6":
            toaster.status()
            oven.status()
        elif choice == "7":
            with input_lock:
                print("Exiting...")
            toaster.cancel()
            oven.stop()
            break
        else:
            with input_lock:
                print("Invalid choice!")

if __name__ == "__main__":
    main()
