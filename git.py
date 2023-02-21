import os, datetime
from github import Github
from seda_integrations.settings import BASE_DIR

ACCESS_TOKEN = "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"
GITHUB_REPO = "test"
GIT_BRANCH = "master"
ENV = "ACC"


def file_manager(path):
    rootdir = path
    folder_list = []
    git_path = path.replace("\\", "/")
    date = datetime.datetime.now()
    x = date.strftime("%H-%M")
    for file in os.listdir(rootdir):
        d = os.path.join(rootdir, file)
        if os.path.isdir(d):
            folder_list.append(d)
    for one_folder in folder_list:
        for j in os.listdir(one_folder):
            file = open(f"{one_folder}/{j}", "a")  # write mode
            upload_file = f"{one_folder}/{j}"
            FOLDER_EMPL_IN_GIT = f"{ENV}/{datetime.date.today()}/{x}/{one_folder}/{j}"
            commit = f"{j} Uploaded"
            upload_to_git(ACCESS_TOKEN, GITHUB_REPO, GIT_BRANCH, upload_file, FOLDER_EMPL_IN_GIT,
                          commit)  # uploading to git
            file.truncate(0)
            file.close()


def upload_to_git(access_tocken, github_repo, git_branch, initial_file, folder_empl_in_git, commit):
    g = Github(access_tocken)

    repo = g.get_user().get_repo(github_repo)

    all_files = []
    contents = repo.get_contents("")

    while contents:
        file_content = contents.pop(0)
        if file_content.type == "dir":
            contents.extend(repo.get_contents(file_content.path))
        else:
            file = file_content
            all_files.append(str(file).replace('ContentFile(path="', '').replace('")', ''))

    with open(initial_file, 'r') as file:
        content = file.read()

    # Upload to github
    if folder_empl_in_git in all_files:
        contents = repo.get_contents(folder_empl_in_git)
        repo.update_file(contents.path, f"{commit}", content, contents.sha, branch=git_branch)
        return folder_empl_in_git + ' UPDATED'
    else:
        repo.create_file(folder_empl_in_git, f"{commit}", content, branch=git_branch)
        return folder_empl_in_git + ' CREATED'



