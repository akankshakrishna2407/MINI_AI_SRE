
import os
from dotenv import load_dotenv
from github import Github, Auth, GithubException

# Load environment variables
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")
GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "develop")


def connect_to_github():
    """Connect to GitHub and return the repository."""

    if not GITHUB_REPO:
        raise ValueError("GITHUB_REPO is missing from .env")

    if GITHUB_TOKEN:
        auth = Auth.Token(GITHUB_TOKEN)
        github = Github(auth=auth)
    else:
        # Useful for public repositories without a token
        github = Github()

    repo = github.get_repo(GITHUB_REPO)

    print("GitHub connection successful!")
    print("Repository:", repo.full_name)

    return github, repo


def get_recent_commits(repo, branch=GITHUB_BRANCH, limit=5):
    """Retrieve recent commits from a branch."""

    print("\n========== RECENT COMMITS ==========")

    commits = repo.get_commits(sha=branch)

    results = []

    for index, commit in enumerate(commits[:limit], start=1):
        author = (
            commit.commit.author.name
            if commit.commit.author
            else "Unknown"
        )

        message = commit.commit.message

        details = {
            "number": index,
            "sha": commit.sha,
            "author": author,
            "message": message,
            "date": str(commit.commit.author.date)
            if commit.commit.author else "Unknown"
        }

        results.append(details)

        print(f"\nCommit {index}")
        print("SHA:", commit.sha)
        print("Author:", author)
        print("Message:", message)
        print("Date:", details["date"])

    return results


def get_commit_details(repo, commit_sha):
    """Retrieve details and modified files of a commit."""

    commit = repo.get_commit(commit_sha)

    print("\n========== COMMIT DETAILS ==========")
    print("Commit:", commit.sha)
    print("Message:", commit.commit.message)

    modified_files = []

    for file in commit.files:
        file_details = {
            "filename": file.filename,
            "status": file.status,
            "additions": file.additions,
            "deletions": file.deletions,
            "changes": file.changes,
            "patch": file.patch
        }

        modified_files.append(file_details)

        print("\nFile:", file.filename)
        print("Status:", file.status)
        print("Additions:", file.additions)
        print("Deletions:", file.deletions)
        print("Changes:", file.changes)
        print("Diff:\n", file.patch or "Patch unavailable")

    return modified_files


if __name__ == "__main__":

    try:
        github, repository = connect_to_github()

        recent_commits = get_recent_commits(repository)

        if recent_commits:
            first_commit_sha = recent_commits[0]["sha"]

            get_commit_details(repository, first_commit_sha)
        else:
            print("No commits found in this branch.")

        github.close()

    except GithubException as error:
        print("GitHub API error:", error)

    except Exception as error:
        print("Error:", error)
