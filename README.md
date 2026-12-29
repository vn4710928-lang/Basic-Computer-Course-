# Basic Computer Course

<div align="center">

**A structured, practical computer-literacy curriculum — from digital foundations to developer workflows.**

[![License: MIT](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE)
[![Modules](https://img.shields.io/badge/Curriculum-20%20modules-2563eb.svg)](lessons/README.md)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20Web-0f766e.svg)](#platform-coverage)

</div>

## Project overview

This repository covers computer fundamentals, hardware, operating systems, office productivity, command-line tools, networking, cybersecurity, cloud services, programming, databases, Git/GitHub and professional IT support. Lessons combine concepts, examples, platform notes, safe procedures and practical tasks.

## Curriculum

| No. | Module | Main coverage |
|---:|---|---|
| 01 | [Computer Fundamentals](lessons/01-computer-fundamentals.md) | Data, IPO, computer types, number systems and units |
| 02 | [Hardware & Peripherals](lessons/02-hardware-and-peripherals.md) | CPU, motherboard, RAM, storage, ports and devices |
| 03 | [Software & Operating Systems](lessons/03-software-and-operating-systems.md) | OS, processes, boot, drivers and filesystems |
| 04 | [Windows Essentials](lessons/04-windows-essentials.md) | Desktop, Settings, File Explorer, accounts and maintenance |
| 05 | [Command-Line Reference](lessons/05-command-line-reference.md) | CMD, PowerShell, Bash, pipes and safe command use |
| 06 | [Keyboard Shortcuts](lessons/06-keyboard-shortcuts.md) | Windows, File Explorer, browsers and Office |
| 07 | [Office Productivity](lessons/07-office-productivity.md) | Word/Writer, Excel/Calc, PowerPoint/Impress and PDF |
| 08 | [Internet & Networking](lessons/08-internet-and-networking.md) | IP, DNS, DHCP, TCP/UDP, Wi-Fi and troubleshooting |
| 09 | [Cybersecurity & Privacy](lessons/09-cybersecurity-and-privacy.md) | MFA, phishing, malware, backups and incident response |
| 10 | [Digital Skills & File Management](lessons/10-digital-skills-and-file-management.md) | Formats, folders, cloud, printing and accessibility |
| 11 | [Troubleshooting & Maintenance](lessons/11-troubleshooting-and-maintenance.md) | Diagnostic workflow and preventive maintenance |
| 12 | [Practical Lab](lessons/12-practical-lab.md) | Guided exercises |
| 13 | [Storage & Backup Engineering](lessons/13-storage-filesystems-and-backups.md) | Filesystems, partitions, checksums and recovery |
| 14 | [Mobile, Cloud & Digital Services](lessons/14-mobile-cloud-and-digital-services.md) | Mobile safety, cloud models and digital payments |
| 15 | [Web Development](lessons/15-web-development-html-css-javascript.md) | HTML, CSS, JavaScript and accessibility |
| 16 | [Python Programming](lessons/16-python-programming-foundations.md) | Syntax, data types, functions, files and exercises |
| 17 | [Databases & SQL](lessons/17-databases-and-sql.md) | Relational design, keys, queries and transactions |
| 18 | [Git & GitHub](lessons/18-git-and-github-workflow.md) | Commits, branches, remotes and pull requests |
| 19 | [AI & Digital Ethics](lessons/19-ai-digital-literacy-and-ethics.md) | AI limitations, privacy, source checking and copyright |
| 20 | [IT Support Practice](lessons/20-it-support-and-professional-practice.md) | Service desk, incident lifecycle and documentation |

## Repository map

- docs/ — syllabus, learning path and glossary.
- lessons/ — twenty subject modules.
- practical/ — exercises, assessment and capstone.
- resources/ — official references and further reading.
- reference/ — command, keyboard shortcut and spreadsheet formula quick references.
- scripts/ — repository documentation validation tools.
- .github/workflows/ — automated documentation quality checks.

## Recommended starting points
1. Read the [syllabus](docs/syllabus.md) and [learning path](docs/learning-path.md).
2. Browse the [lesson index](lessons/README.md).
3. Use the [glossary](docs/glossary.md).
4. Complete the [assessment](practical/assessment-checklist.md) and [capstone](practical/capstone-project.md).

## Platform coverage
Windows 10/11, common GNU/Linux distributions, web browsers, Microsoft Office/Microsoft 365 and LibreOffice. Features and shortcuts vary by release, locale and configuration. macOS concepts are included where noted; this is not a full macOS administration manual.

## Quality, safety and source policy
Commands are labelled by shell. Read explanations before running them. Disk, partition, account, permission and deletion operations can cause permanent loss. Practise in a disposable environment and back up important data.

Lessons use original explanations and link to public official references. Publicly accessible material is not automatically public domain. Respect licences and do not commit credentials, private data or copyrighted course books.

## Contribution and security
Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes and [SECURITY.md](SECURITY.md) before reporting a security concern. Automated documentation link and structure checks run on pushes and pull requests.

## Scope
This is an independent educational resource. It is not an official NIELIT CCC course, accredited qualification or guarantee of employment. Check the relevant awarding body's current requirements for formal certification.

<div align="center">**Understand technology. Build practical skills. Work safely.**</div>


## Offline Personal IT Teacher

This repository also contains an offline-first, adaptive IT learning assistant built for practical learning in Termux/Debian. Its source code, teacher instructions, development progress and troubleshooting log are maintained separately:

- **[Offline Personal IT Teacher — project overview](termux-lab/mentor-system/README.md)**
- [Teacher instructions and lesson method](termux-lab/mentor-system/TEACHER.md)
- [Development and learner progress](termux-lab/mentor-system/PROGRESS.md)
- [Known issues and troubleshooting log](termux-lab/mentor-system/ERROR-LOG.md)

The teacher project uses curated study material as its primary knowledge source and a local language model as supplementary support. Runtime assets (model weights, databases, temporary builds and the external inference-engine checkout) are intentionally excluded from Git. See the project README for implementation status and validation notes.
