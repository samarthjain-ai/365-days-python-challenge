import re

def validate_repo(repo_name):

    if len(repo_name) < 3 or len(repo_name) > 30:
        return "Invalid"

    elif not re.fullmatch(r"[a-z0-9-]+", repo_name):
        return "Invalid"

    else:
        return "Valid"


print(validate_repo("dukeplace"))
print(validate_repo("my-project-01"))
print(validate_repo("My Project"))
print(validate_repo("ab"))
print(validate_repo("project@123"))