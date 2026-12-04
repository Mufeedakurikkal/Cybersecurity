# Linux Process Management

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)

## 1. Introduction to Linux Processes

A process is a program or application that is currently running in a Linux system.

Each process has a unique Process ID (PID).

## 2. Viewing Running Processes

Used the `ps` command to view processes running in the current terminal.

```bash
ps
```

Used `ps aux` to display processes across the system.

```bash
ps aux
```

Important columns:
- USER: Account running the process.
- PID: Process ID.
- %CPU: CPU usage.
- %MEM: Memory usage.
- TTY: Associated terminal.
- STAT: Process state.
- COMMAND: Running command.

## 3. Finding Processes Using pgrep

Searched for Bash processes:

```bash
pgrep bash
```

Displayed process IDs and command names:

```bash
pgrep -a bash
```

## 4. Monitoring Processes Using top

Used `top` to monitor running processes in real time.

```bash
top
```

Useful keyboard shortcuts:
- q: Exit top.
- P: Sort by CPU usage.
- M: Sort by memory usage.
- k: Send a signal to a process.

## 5. Creating a Background Process

Created a test process that runs for 300 seconds:

```bash
sleep 300 &
```

The `&` symbol runs the process in the background.

## 6. Finding the Test Process

Used `pgrep` to find the process:

```bash
pgrep -a sleep
```

The test process was identified with PID 629.

## 7. Terminating a Process

Terminated the test process using its PID:

```bash
kill 629
```

Verified that the process had stopped:

```bash
pgrep -a sleep
```

No output confirmed that the test process was no longer running.

## Key Learning Outcomes

- Understanding Linux processes and PIDs.
- Viewing processes using ps.
- Finding processes using pgrep.
- Monitoring system activity using top.
- Creating background processes.
- Terminating processes using kill.

## Practical Progress

- [x] Used ps command
- [x] Viewed all processes using ps aux
- [x] Searched for processes using pgrep
- [x] Monitored processes using top
- [x] Created a background process
- [x] Identified a process using its PID
- [x] Terminated a test process using kill
- [x] Verified process termination
