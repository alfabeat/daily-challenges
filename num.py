

def alphanumeric(password: str) -> bool:
    if password == "" or password.count(" ")+password.count("_") > 0 or password.isalnum() == False:
        return False
    return True



tests = [
    ("hello world_", False),
    ("PassW0rd", True),
    ("     ", False)
]
for s, b in tests:
    if alphanumeric(s)==b:
        print("Test passed")
        