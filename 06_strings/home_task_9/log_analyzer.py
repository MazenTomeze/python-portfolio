# log_analyzer.py
ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    """Check if The name in line return it only"""
    start = line.find(name + "=")
    if start == -1:
        return ""
    start += len(name) + 1
    end = line.find(" ", start)
    if end == -1:
        end = len(line)
    return line[start:end]
    

def get_status(line):
    """ Return The second Word in line (ok , failed) """
    return line.split()[1]


def count_status(status):
    """ How many lines of LOG have this status """
    counter = 0
    split_log = LOG.strip().splitlines()
    for line in split_log:
        if get_status(line) == status:
            counter += 1
    return counter


def show_summary():
    """Print the number of lines, failed, and OK."""
    lines = len(LOG.strip().splitlines())
    failed = count_status("FAILED")
    ok = count_status("OK")
    print("Lines:", lines)
    print("Failed:", failed)
    print("OK:", ok)


def search(keyword):
    """Print every line containing keyword, then the match count."""
    matches = 0
    line_num = 1
    for line in LOG.strip().splitlines():
        if keyword.lower() in line.lower():
            print(f"{line_num}: {line}")
            matches += 1
        line_num += 1
    print("Matches:", matches)


def ip_report(ip):
    """Print each failed login from ip, the total, and an ALERT if needed."""
    total = 0
    for line in LOG.strip().splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            time = line.split()[0]
            user = get_field(line, "user")
            print(time, user)
            total += 1
    print("Failed logins from " + ip + ": " + str(total))
    if total >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    """ Hide UserName """
    if len(word) <= 2:
        return "*" * len(word)
    return word[0] + "*" * (len(word) - 2) + word[-1]


def show_masked():
    for line in LOG.strip().splitlines():
        user = get_field(line, "user")
        if user != "":
            line = line.replace("user=" + user, "user=" + mask(user))
        print(line)


def show_menu():
    """Print the title and the five menu lines."""
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("Keyword: ").strip()
        search(keyword)
    elif choice == "3":
        ip = input("IP: ").strip()
        ip_report(ip)
    elif choice == "4":
        show_masked()
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")