# fix_the_accounts.py
EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
#Semantic Error: The counter must be outside the loop.
    counts = {}
    for user, status in events:
        if status == "FAILED":
#Runtime Error: Start from 0 when the user does not exist.
            counts[user] = counts.get(user, 0) + 1
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
#semnantic Error: The comparison should be greater than or equal to the limit.
        if counts[user] >= limit:
            locked.append(user)
#Runtime Error: sort() return none, so we should return the sorted list instead of calling sort() on it.
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for event in events:
#Semantic Error: The set should include the user from each event.
        users.add(event[0])
    return users


counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))
