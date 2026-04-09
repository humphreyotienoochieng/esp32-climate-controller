import serial
import serial.tools.list_ports
import time


PORT = 'COM7'
BAUD_RATE = 115200  
FILE_NAME = "output.csv"

def main():
    try:
        print(f"Attempting to connect to {PORT} at {BAUD_RATE} baud...")
        # Initialize serial connection
        ser = serial.Serial(port=PORT, baudrate=BAUD_RATE, timeout=1)
        print(f"Successfully connected to {ser.name}!")
    
        time.sleep(2)

        with open(FILE_NAME, "a", encoding="utf-8") as f:
            print(f"Logging data to {FILE_NAME}. Press Ctrl+C to stop.")
            
            while True:
                # Check if there is data waiting in the serial buffer
                if ser.in_waiting > 0:
                    # Read bytes until newline, decode to string, and remove whitespace
                    line_bytes = ser.readline()
                    try:
                        line_string = line_bytes.decode('utf-8').strip()
                        
                        if line_string:
                            # 1. Print to console so you can see it live
                            print(f"Data: {line_string}")
                            
                            # 2. Write to the CSV file
                            f.write(line_string + "\n")
                            
                            # 3. Flush the internal buffer to the physical disk
                            f.flush()
                            
                    except UnicodeDecodeError:
                        print("Received garbled data, skipping line...")

    except serial.SerialException as e:
        print(f"\n[ERROR]: Could not open {PORT}.")
        print(f"Details: {e}")
        print("\nTroubleshooting:")
        print(f"- Is the ESP32 plugged in?")
        print(f"- Is the PlatformIO Serial Monitor CLOSED?")
        print(f"- Is the port really {PORT}?")
        
    except KeyboardInterrupt:
        print("\nLogging stopped by user.")
        
    finally:
        # Ensure the port is closed when the script exits
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Serial port closed.")

if __name__ == "__main__":
    main()