import subprocess


def commit_to_git_in_the_past(date, message):
    """Commits to Git with a past date.

    Args:
      date: The date to commit with.
      message: The commit message.
    """

    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "--date", date, "-m", message])
    subprocess.run(["git", "push"])


commit_to_git_in_the_past("2025-08-13", "My commit message")
# commit_to_git_in_the_past("2025-08-12", "My commit message")
# commit_to_git_in_the_past("2025-08-20", "My commit message")
# commit_to_git_in_the_past("2025-08-22", "My commit message")
# commit_to_git_in_the_past("2025-08-26", "My commit message")
# commit_to_git_in_the_past("2025-08-28", "My commit message")
