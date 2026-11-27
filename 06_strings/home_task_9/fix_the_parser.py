# fix_the_parser.py
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
#Semantic Error: Add 1 to include the last digit in the line
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
#Semantic Error: lower() returns a new string, so return the lowercase result. 
    return user.lower()


def is_failed(line):
    """Return True if the line reports a failed login."""
#Semantic Error: String matching is case-sensitive, so use "FAILED" to match.
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    # Runtime Error: The value at a given index in a string cannot be updated, unlike in a list.
    new_user_name = "*" + user[1:]
    return new_user_name

print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# Runtime Error
print(f"Length: {len(LINE)}")