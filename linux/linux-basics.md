# Linux Basics – Cybersecurity Practice

## Environment
- Operating System: Ubuntu
- Platform: WSL2 (Windows 11)

## 1. Basic Linux Commands

| Command | Purpose |
|---|---|
| `whoami` | Displays the current username |
| `pwd` | Displays the current directory |
| `uname -a` | Displays system information |
| `ls` | Lists files and directories |
| `id` | Displays user ID and group information |

## 2. File and Directory Management

| Command | Purpose |
|---|---|
| `mkdir` | Creates a directory |
| `cd` | Changes directory |
| `touch` | Creates an empty file |
| `cat` | Displays file contents |
| `echo` | Prints or writes text |
| `ls -l` | Displays detailed file information |

## 3. Linux File Permissions

Command practised:

`chmod 600 security-notes.txt`

This changes file permissions.

- Owner: Read and write
- Group: No permissions
- Others: No permissions

## 4. Users and Groups

Commands practised:

- `whoami`
- `id`
- `cat /etc/passwd`
- `cat /etc/group`

These commands help understand Linux users, user IDs, groups and account information.

## 5. Package Management

Command practised:

`sudo apt update`

This refreshes the package information from configured repositories.

## Learning Progress

- [x] Linux environment setup using WSL2
- [x] Basic Linux commands
- [x] File and directory management
- [x] File permissions
- [x] Users and groups
- [x] Package management
