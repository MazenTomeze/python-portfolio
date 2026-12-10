# port_book.py

SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port): 
    """Return a string describing the service running on the given port."""
    return SERVICES.get(port, "unknown")

count_unknown = []
count_known = []
while True:
    input_port = input("Port (or done): ")
    if input_port == "done":
        break
    if not input_port.isdecimal():
        print("Not a number.")
    else:
        input_port = int(input_port)
        print(f"{input_port}: {describe(input_port)}")
        if describe(input_port) == "unknown":
            count_unknown.append(input_port)
        else:
            count_known.append(input_port)

print(f"Known: {len(count_known)}, Unknown: {len(count_unknown)}")
print(f"Unknown ports: {sorted(count_unknown)}")