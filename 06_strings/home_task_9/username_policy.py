# username_policy.py
# Check New Username Valid 


MIN_LENGTH = 3 
MAX_LENGTH = 12


def clean(user_name):
    """ Return Clean UserName [stripped and in lowercase.] """
    return user_name.strip().lower()


def bad_character(user_name):
    """  Returns the first character that is not a letter, a digit, or _, or "".   """
    for ch in user_name:
        if ch.isdecimal() or ch.isalpha() or ch == "_":
            continue
        return ch
        #return f"Rejected [{user_name}]: the character {ch} is not allowed."
    return ""


def policy_problem(user_name):
    """ Check UserName Policy And return The Problem """
    if not MAX_LENGTH >= len(user_name) >= MIN_LENGTH:
        return f"Rejected [{user_name}]: length must be 3 to 12."

    
    if not user_name[0].isalpha():
        return f"Rejected [{user_name}]: it must start with a letter."

    
    ch = bad_character(user_name)
    if ch != "":
        return f"Rejected [{user_name}]: the character {ch} is not allowed."

    return ""


user_name = input("New username: ")
user_name = clean(user_name)
problem = policy_problem(user_name)


if problem == "":
    print(f"Accepted [{user_name}]")
else:
    print(problem)