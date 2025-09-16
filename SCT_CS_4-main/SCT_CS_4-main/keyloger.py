log_file = "key_log.txt"

print("Type your input (Ctrl+C to stop):")

try:
    with open(log_file, "a") as f:
        while True:
            line = input()
            f.write(line + "\n")
except KeyboardInterrupt:
    print("\nExiting and saving log.")
