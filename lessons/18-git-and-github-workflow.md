# 18 — Git & GitHub Workflow

## Concepts
Git is a distributed version-control system. A repository stores project history. A commit records a snapshot and metadata; a branch is a movable line of development; a remote is another repository location.

## Configure Git
~~~bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
~~~
Use an email address you are comfortable associating with public commits. Never store access tokens or passwords in repository files.

## Everyday workflow
~~~bash
git status
git add README.md
git commit -m "docs: improve course overview"
git log --oneline
git diff
git branch
git switch -c docs/new-module
~~~

## Remote workflow
~~~bash
git remote -v
git remote add origin https://github.com/OWNER/REPOSITORY.git
git fetch origin
git pull
git push -u origin main
~~~
Use the repository's actual URL and default branch. Authentication may use a credential manager, SSH key or browser-based flow; do not paste tokens into chat or commit them.

## Collaboration
1. Read project guidance and open issues.
2. Create a focused branch.
3. Make a small, logical change.
4. Run checks and inspect the diff.
5. Commit with a clear message.
6. Push and open a pull request.
7. Respond to review feedback and update the branch.

## Merge strategies
Merge commits preserve branch history; squash combines pull-request commits; rebase replays commits. Follow the project's policy.

## .gitignore and secrets
Ignore generated files, local configuration and environment files. If a secret is committed, revoke or rotate it immediately. Deleting it in a later commit does not remove historical copies.

## Useful commands
- git clone URL: copy a remote repository.
- git fetch: download remote updates without merging.
- git pull: fetch and integrate updates.
- git status: inspect working tree.
- git diff and git diff --staged: inspect changes.
- git restore FILE: discard local changes; may destroy uncommitted work.
- git revert COMMIT: create a new commit reversing an earlier commit.
- git tag: manage release labels.

Reference: [Pro Git Book](https://git-scm.com/book/en/v2).
