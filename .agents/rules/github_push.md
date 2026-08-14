# GitHub Push Account Selection Rule

Whenever the user requests to push code to GitHub:
1. Always ask the user which GitHub account/profile they want to use before attempting `git push`.
2. Do not assume or default to any active cached GitHub CLI or git credentials without confirming with the user first.
