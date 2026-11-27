# ip_check.py
# asks about the IPv4 address and verifies its validity.


def is_valid_part(part):
    """Check if only have digits and equal  or less 255""" 
    return part.isdecimal() and int(part) <= 255


def ip_problem(address):
    """Return the first problem or an empty string"""
    if address.count(".") != 3:
        return "Invalid: it needs exactly 3 dots."
    parts = address.split(".")
    for part in parts:
        if part == "":
            return "Invalid: a part is empty."
        if not is_valid_part(part):
            return f"Invalid: {part} is not a number from 0 to 255."
    return ""


address = input("IPv4 address: ").strip()
problem = ip_problem(address)


if problem == "":
    print(f"{address} is valid.")
else:
    print(problem)