# 05 — Command-Line Reference

Commands are shell-specific. Read help before using unfamiliar options. Practice in a test folder, not with important files.

## Fundamentals
A shell reads a command, arguments and options. Absolute paths identify locations from a filesystem root or drive; relative paths are interpreted from the current directory. Quote paths containing spaces. A pipe sends one command's output to another.

## Windows Command Prompt (CMD)

| Command | Purpose | Example |
|---|---|---|
| help | List built-in commands | help |
| dir | List directory contents | dir |
| cd | Change directory | cd Documents |
| cd .. | Move to parent | cd .. |
| mkdir | Create directory | mkdir Practice |
| copy | Copy files | copy notes.txt backup.txt |
| move | Move files | move notes.txt Archive |
| ren | Rename file | ren old.txt new.txt |
| type | Display text file | type notes.txt |
| cls | Clear screen | cls |
| ipconfig | Show IP configuration | ipconfig /all |
| ping | Test reachability | ping example.com |
| tracert | Trace network route | tracert example.com |
| nslookup | Query DNS | nslookup example.com |
| whoami | Show current identity | whoami |
| systeminfo | Show system details | systeminfo |
| tasklist | List processes | tasklist |
| sfc | Check protected system files | sfc /scannow (elevated terminal) |

## Windows PowerShell

PowerShell uses cmdlets, commonly in Verb-Noun form, and passes objects through pipelines.

| Cmdlet | Purpose | Example |
|---|---|---|
| Get-Help | Read help | Get-Help Get-Process -Examples |
| Get-Command | Find commands | Get-Command *service* |
| Get-Location | Current path | Get-Location |
| Set-Location | Change directory | Set-Location Documents |
| Get-ChildItem | List items | Get-ChildItem |
| New-Item | Create item | New-Item -ItemType Directory Practice |
| Copy-Item | Copy item | Copy-Item a.txt b.txt |
| Move-Item | Move item | Move-Item a.txt Archive |
| Rename-Item | Rename item | Rename-Item a.txt notes.txt |
| Get-Content | Read text | Get-Content notes.txt |
| Select-String | Search text | Select-String -Path *.txt -Pattern "CPU" |
| Get-Process | List processes | Get-Process |
| Get-Service | List services | Get-Service |
| Get-NetIPConfiguration | Network settings | Get-NetIPConfiguration |
| Test-Connection | Test network response | Test-Connection example.com -Count 4 |

## Linux shell

| Command | Purpose | Example |
|---|---|---|
| pwd | Print working directory | pwd |
| ls | List files | ls -lah |
| cd | Change directory | cd Documents |
| mkdir | Create directory | mkdir practice |
| touch | Create empty file | touch notes.txt |
| cp | Copy | cp notes.txt backup.txt |
| mv | Move/rename | mv old.txt new.txt |
| cat | Print file | cat notes.txt |
| less | View text pagewise | less notes.txt |
| head / tail | Show start/end | head -n 10 notes.txt |
| grep | Search text | grep -n "CPU" notes.txt |
| find | Search paths | find . -name "*.txt" |
| man | Read manual | man ls |
| whoami | Current user | whoami |
| df -h | Filesystem space | df -h |
| du -sh | Directory size | du -sh Documents |
| free -h | Memory usage | free -h |
| ps aux | Process list | ps aux |
| ip addr | Network interfaces | ip addr |
| ping | Test connectivity | ping -c 4 example.com |
| curl | Transfer URL data | curl -I https://example.com |

## Pipes and redirection
The pipe symbol sends output to another command. In CMD/Linux, > writes output to a file (overwrites) and >> appends. PowerShell supports redirection with its own output/encoding behaviour.

Example (Linux):
~~~bash
ls -lah | less
grep -n "error" application.log
echo "Practice note" > practice.txt
~~~

## Dangerous operations
Commands such as recursive deletion, disk formatting, partition cleaning, registry edits and forceful process termination can destroy data or disrupt a system. Never run commands copied from unknown sources. Understand every option and back up important files first.

Official references: [Windows commands](https://learn.microsoft.com/windows-server/administration/windows-commands/windows-commands), [PowerShell](https://learn.microsoft.com/powershell/), [Ubuntu command-line tutorial](https://ubuntu.com/tutorials/command-line-for-beginners).
