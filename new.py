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


commit_to_git_in_the_past("2024-03-07", "My commit message")
