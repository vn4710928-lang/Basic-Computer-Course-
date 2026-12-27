# Command-Line Cheat Sheet

This is a quick index, not a substitute for the detailed explanations in [Module 05](../lessons/05-command-line-reference.md). Syntax differs by shell and OS. Run examples only in a test folder.

## Navigation and files

| Task | Windows CMD | PowerShell | Linux / Bash |
|---|---|---|---|
| Current folder | cd | Get-Location | pwd |
| List files | dir | Get-ChildItem | ls -lah |
| Change folder | cd PATH | Set-Location PATH | cd PATH |
| Parent folder | cd .. | Set-Location .. | cd .. |
| Create folder | mkdir NAME | New-Item -ItemType Directory NAME | mkdir -p NAME |
| Copy file | copy A B | Copy-Item A B | cp A B |
| Move file | move A B | Move-Item A B | mv A B |
| Rename file | ren A B | Rename-Item A B | mv A B |
| Read text | type FILE | Get-Content FILE | cat FILE |
| Search text | findstr TEXT FILE | Select-String TEXT FILE | grep -n TEXT FILE |
| Find files | where /r PATH NAME | Get-ChildItem -Recurse -Filter NAME | find PATH -name NAME |
| Clear screen | cls | Clear-Host | clear |

## System and processes

| Task | CMD | PowerShell | Linux |
|---|---|---|---|
| Current user | whoami | whoami | whoami |
| Computer name | hostname | hostname | hostname |
| System information | systeminfo | Get-ComputerInfo | uname -a |
| Processes | tasklist | Get-Process | ps aux |
| Disk free | wmic (deprecated on many systems) | Get-Volume | df -h |
| Memory | systeminfo | Get-CimInstance Win32_OperatingSystem | free -h |
| File hash | certutil -hashfile FILE SHA256 | Get-FileHash FILE -Algorithm SHA256 | sha256sum FILE |

## Network diagnostics

| Task | Windows | Linux |
|---|---|---|
| IP configuration | ipconfig /all | ip addr |
| Routes | route print | ip route |
| DNS lookup | nslookup example.com | dig example.com or nslookup |
| Connectivity | ping example.com | ping -c 4 example.com |
| Route trace | tracert example.com | traceroute / tracepath |
| Connections | netstat -ano | ss -tulpn |

## Git essentials
- git status — inspect working tree.
- git add FILE — stage a file.
- git diff --staged — inspect staged changes.
- git commit -m "message" — record a commit.
- git log --oneline — compact history.
- git switch -c BRANCH — create and switch branch.
- git fetch — retrieve remote updates.
- git pull — integrate remote updates.
- git push — publish local commits.

## Safety
Deletion, recursive operations, formatting, partitioning, permission changes and forced process termination can be destructive. Verify current path and exact target. Never run an unknown command copied from a message or website with administrator/root privileges.
