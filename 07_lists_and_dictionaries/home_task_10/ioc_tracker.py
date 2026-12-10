# ioc_tracker.py
# Track indicators of compromise (IOCs) in a login log.
from asyncio import events


ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


# Step 1
def failed_events():
    """Return a list of the FAILED tuples in LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed


# Step 2
def count_by_ip(events):
    """Return a dictionary: IP address -> number of events."""
    counts = {}
    for time, status, user, ip in events:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1
    return counts


# Step 3
def users_of(events):
    """Return the set of user names in events."""
    users = []
    for time, status, user, ip in events:
        users.append(user)

    return set(users)


# Step 4
def group_by_user(events):
    """Return a dictionary: user -> list of IP addresses."""
    user_ips = {}
    for time, status, user, ip in events:
        if user not in user_ips:
            user_ips[user] = []
        user_ips[user].append(ip)
    return user_ips


# Step 5
def top_ip(counts):
    """Return a tuple (ip, count) with the largest count."""
    pass


# Step 6
def show_summary():
    """Display the numbers of events, failures, IPs, and users."""
    pass


# Step 7
def show_counts():
    """Display the failures of each IP and the top IP."""
    pass


# Step 8
def show_user(user):
    """Display the failures of one user and the IPs used."""
    pass


# Step 9
def show_blocked():
    """Display the block-listed IPs that appear in LOG."""
    pass


# Step 10
def watch(ip):
    """Add ip to the watchlist and display how often it appears."""
    pass


# Step 11
def show_menu():
    """Display the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


# TEST BLOCK
# After you finish a step: remove the # at the start of its test line,
# run the file, compare with the expected output, then put the # back.

# Step 1 test. Expected:
#     7
# print(len(failed_events()))

# Step 2 test. Expected:
#     [('192.0.2.7', 4), ('198.51.100.4', 1), ('203.0.113.9', 2)]
# print(sorted(count_by_ip(failed_events()).items()))

# Step 3 test. Expected:
#     ['admin', 'guest', 'root', 'sara']
# print(sorted(users_of(failed_events())))

# Step 4 test. Expected:
#     ['192.0.2.7', '203.0.113.9', '192.0.2.7']
# print(group_by_user(failed_events())["admin"])

# Step 5 test. Expected:
#     ('192.0.2.7', 4)
# print(top_ip(count_by_ip(failed_events())))

# Step 6 test. Expected:
#     Events: 10
#     Failed: 7
#     Unique IPs: 4
#     Users with failures: admin, guest, root, sara
# show_summary()

# Step 7 test. Expected:
#     192.0.2.7: 4 ALERT
#     198.51.100.4: 1
#     203.0.113.9: 2
#     Top: 192.0.2.7 (4)
# show_counts()

# Step 8 test. Expected:
#     admin: 3 failures from 192.0.2.7, 203.0.113.9
# show_user("admin")

# Step 9 test. Expected:
#     Block-listed IPs seen: 203.0.113.9
# show_blocked()

# Step 10 test. Expected:
#     Watching 192.0.2.7: 4 events
#     Watchlist: 192.0.2.7
# watch("192.0.2.7")

# Step 11 test. Expected:
#     IOC TRACKER
#     1. Summary
#     2. Failures by IP
#     3. Look up a user
#     4. Block-list check
#     5. Watch an IP
#     q. Quit
# show_menu()

# MAIN PROGRAM: already written. It works once every step is done.
show_menu()
choice = input("Choice: ").strip().lower()
while choice != "q":
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        show_user(input("User: ").strip().lower())
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        watch(input("IP: ").strip())
    else:
        print("Unknown choice.")
    choice = input("Choice: ").strip().lower()
print("Bye.")
