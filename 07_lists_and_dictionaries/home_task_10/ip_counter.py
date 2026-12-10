# ip_counter.py

def count_ips(ips):
    """Number of times an IP address appears."""
    counts = {}
    for ip in ips:
        if ip not in counts:
            counts[ip] = 1
        else:
            counts[ip] += 1
    return counts
  

def most_frequent(counts):
    """Return the most frequent IP address"""
    max_ip = ""
    max_count = 0
    for count in sorted(counts):
        if counts[count] > max_count:
            max_count = counts[count]
            max_ip = count
    return (max_ip , max_count)



ips = input("IP addresses: ").split()
if not ips:
    print("No addresses.")
else:
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")

    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    max_ip, max_count = most_frequent(counts)
    print(f"Most frequent: {max_ip} ({max_count})")