
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get GitHub token
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    print("GitHub token not found!")
    exit()

# GitHub API request
headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

url = "https://api.github.com/repos/akankshakrishna2407/MINI_AI_SRE"

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    print("GitHub connection successful!")
    print("Repository:", data["full_name"])
    print("Visibility:", "Private" if data["private"] else "Public")
else:
    print("GitHub connection failed!")
    print("Status code:", response.status_code)
    print("Error:", response.text)
