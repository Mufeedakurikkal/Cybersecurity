# Linux System Logs and Log Analysis

## Overview

System log analysis is an important activity in cybersecurity. Linux systems maintain logs that record authentication events, user activities, system operations, service status, kernel messages, warnings and errors.

Security professionals analyse these logs to identify unusual activities, investigate authentication events, troubleshoot system problems and detect potential security incidents.

In this practical exercise, I explored Linux log files and used commands such as `grep`, `tail` and `journalctl` to investigate system activity and authentication-related events.

## Environment

- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Shell: Bash
- User Account: mufeeda

---

## 1. Exploring the Linux Log Directory

Linux stores many system log files inside the `/var/log` directory.

### Command

```bash
ls -l /var/log
```

### Purpose

This command lists the files and directories inside `/var/log`, including their permissions, ownership, sizes and modification dates.

### Important Log Files

| Log File | Purpose |
|---|---|
| `/var/log/auth.log` | Records authentication-related events, login sessions and sudo activity. |
| `/var/log/syslog` | Contains general system activity and service messages. |
| `/var/log/kern.log` | Contains kernel-related messages. |
| `/var/log/dmesg` | Contains kernel ring-buffer messages, often related to hardware and system startup. |
| `/var/log/wtmp` | Stores login and logout records. |
| `/var/log/btmp` | Stores failed login attempts when supported and configured. |
| `/var/log/dpkg.log` | Records package installation, removal and upgrade activities. |
| `/var/log/apt/` | Contains package manager activity logs. |

### Observation

I identified different log files available in the Linux system and learned that each log file serves a different monitoring and troubleshooting purpose.

---

## 2. Analysing Authentication Logs

Authentication logs are particularly important in cybersecurity because they provide information about user authentication, administrative commands and login sessions.

### Command

```bash
sudo tail -20 /var/log/auth.log
```

### Purpose

- `sudo`: Executes the command with administrative privileges.
- `tail`: Displays the end of a file.
- `-20`: Displays the last 20 lines.
- `/var/log/auth.log`: Specifies the authentication log file.

### Observation

The output contained authentication-related events, including:

- User session creation.
- User session termination.
- Switching between user accounts using `su`.
- Administrative activity using `sudo`.
- PAM (Pluggable Authentication Modules) session messages.

I observed entries related to switching to the `testuser` account and executing administrative commands.

One warning mentioned:

```text
pam_systemd: Failed to check if /run/user/1001/bus exists, ignoring: Permission denied
```

### Analysis

This warning was related to a systemd session check while switching users. It did not, by itself, indicate a failed login or a security attack.

This exercise helped me understand that log messages containing the word `Failed` must be interpreted in context.

---

## 3. Searching Authentication Logs Using grep

The `grep` command helps search log files for specific words or patterns.

I used it to search for authentication-related failures.

### Command 1

```bash
sudo grep -i "failed" /var/log/auth.log
```

### Purpose

- `grep`: Searches for matching text.
- `-i`: Makes the search case-insensitive.
- `"failed"`: Specifies the search keyword.
- `/var/log/auth.log`: Specifies the log file.

### Observation

The search returned systemd permission warnings and a record of my own sudo command.

These entries were not evidence of failed login attempts.

### Command 2

```bash
sudo grep -iE "authentication failure|failed password|invalid user" /var/log/auth.log
```

### Purpose

This command searches for three authentication-related patterns:

- `authentication failure`
- `failed password`
- `invalid user`

The `-E` option enables extended regular expressions, allowing the use of `|` as an OR operator.

### Observation

No matching failed-authentication events were identified.

The output contained a record of the grep command executed using sudo.

### Security Relevance

Searching authentication logs for failed login attempts is a basic security monitoring technique.

Repeated failed authentication attempts, unexpected usernames and suspicious login activity may require further investigation.

However, the absence of matching entries in this particular log does not prove that no failed authentication attempts have ever occurred.

---

## 4. Exploring Login History Files

Linux maintains files that store information about login sessions.

### Checking the wtmp File

Command:

```bash
ls -l /var/log/wtmp
```

### Observation

The file existed and had a size of 1,152 bytes.

The `wtmp` file stores login and logout history.

I also attempted to use:

```bash
last
```

However, the command was not available in my initial Ubuntu installation. The terminal suggested installing `wtmpdb`.

### Checking the btmp File

Command:

```bash
ls -l /var/log/btmp
```

### Observation

The output showed:

```text
-rw-rw---- 1 root utmp 0 Aug 27 14:10 /var/log/btmp
```

The file size was 0 bytes.

### Analysis

The `btmp` file is used to record failed login attempts when the relevant authentication logging is configured.

An empty file means there were no records stored in that file at the time of inspection. It does not establish that no failed login attempts occurred elsewhere or previously.

### Security Relevance

Analysing login history can help security professionals investigate:

- Unexpected login sessions.
- Unusual login times.
- Repeated authentication failures.
- Potential unauthorised access.

---

## 5. Analysing System Journal Logs Using journalctl

Modern Linux distributions using systemd maintain system journal logs.

The `journalctl` command is used to view and analyse these records.

### Command

```bash
sudo journalctl -n 20
```

### Purpose

Displays the 20 most recent journal entries.

### Observation

The output contained messages from:

- systemd services.
- Kernel processes.
- WSL-related services.
- sudo sessions.
- System maintenance tasks.

I identified entries related to temporary-file cleanup, log rotation, networking and administrative commands.

### Understanding Journal Priorities

Linux journal entries have different priority levels.

| Priority | Level | Description |
|---|---|---|
| 0 | Emergency | System is unusable. |
| 1 | Alert | Immediate action is required. |
| 2 | Critical | Critical conditions. |
| 3 | Error | Error conditions. |
| 4 | Warning | Warning conditions. |
| 5 | Notice | Normal but significant conditions. |
| 6 | Info | Informational messages. |
| 7 | Debug | Debugging messages. |

---

## 6. Filtering Warning-Level Logs

### Command

```bash
sudo journalctl -p warning -n 20
```

### Purpose

Displays up to 20 recent journal entries with warning priority or higher severity.

### Observation

The output included:

- PCI-related warnings.
- Kernel and WSL graphics integration messages.
- systemd-sysctl messages.
- Cron service warnings.
- Chronyd time synchronisation warnings.
- WSL networking messages.

One observed message was:

```text
chronyd: System clock wrong by 30.89354
```

Another message indicated that the system clock could not be adjusted.

### Analysis

These messages appeared in the WSL environment and were not automatically evidence of a security incident.

Accurate timestamps are important in cybersecurity because analysts use them to correlate events across different systems and investigate incidents.

---

## 7. Filtering Error-Level Logs

### Command

```bash
sudo journalctl -p err -n 10
```

### Purpose

Displays up to 10 recent journal entries with error priority or higher severity.

### Observation

The output included:

- PCI configuration access messages.
- WSL graphics-related messages.
- Chronyd system clock adjustment errors.
- A WSL network connection error.

Example:

```text
chronyd: Could not step system clock
```

Another observed message:

```text
WSL ERROR: CheckConnection
```

### Analysis

These messages appeared to be related to the WSL virtualised environment, system clock synchronisation and networking.

No clear evidence of a security attack was identified from the entries examined.

Further investigation would be required to determine whether any persistent system or network issue exists.

---

## 8. Commands Practised

| Command | Purpose |
|---|---|
| `ls -l /var/log` | Lists Linux log files and their details. |
| `sudo tail -20 /var/log/auth.log` | Displays recent authentication log entries. |
| `sudo grep -i "failed" /var/log/auth.log` | Searches authentication logs for the word failed. |
| `sudo grep -iE "authentication failure\|failed password\|invalid user" /var/log/auth.log` | Searches for specific authentication failure patterns. |
| `ls -l /var/log/wtmp` | Checks the login history file. |
| `ls -l /var/log/btmp` | Checks the failed login history file. |
| `sudo journalctl -n 20` | Displays recent system journal entries. |
| `sudo journalctl -p warning -n 20` | Filters warning-level and higher-severity entries. |
| `sudo journalctl -p err -n 10` | Filters error-level and higher-severity entries. |

---

## 9. Skills Gained

Through this practical exercise, I gained hands-on experience with:

- Exploring Linux system log directories.
- Understanding different types of Linux log files.
- Investigating authentication-related events.
- Searching log files using grep.
- Understanding sudo and user session records.
- Exploring login history files.
- Analysing system journal entries.
- Filtering logs based on severity levels.
- Identifying system warnings and errors.
- Interpreting log messages in the context of a WSL environment.
- Distinguishing routine system messages from potential security indicators.

---

## 10. Conclusion

This practical exercise provided hands-on experience with Linux system logging and basic log analysis.

I learned how to investigate authentication activity, search for failed login patterns, explore login history files and analyse system events using journalctl.

I also learned that not every warning or error represents a security incident. Understanding the context of an event is essential before identifying it as suspicious.

These skills provide a foundation for further learning in security monitoring, log analysis, incident detection and Security Operations Centre (SOC) activities.
log analysis,incident detection and security operations centre(soc)activities
