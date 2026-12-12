# Python for Cybersecurity – Log Analysis Basics

## Objective
Develop a Python script to analyze authentication logs and identify suspicious login activity.

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2
- Python: 3.14.4

## Files
- `sample_auth.log` – Sample authentication log entries.
- `log_analyzer.py` – Python script for log analysis.

## Practical Tasks

1. Read authentication logs using Python.
2. Count failed login attempts.
3. Count successful logins.
4. Identify failed attempts by IP address.
5. Identify failed attempts by username.
6. Flag IP addresses and usernames with three or more failed attempts.

## Results

- Total failed login attempts: 4
- Total successful logins: 2
- IP address 192.168.1.10: 3 failed attempts
- IP address 192.168.1.20: 1 failed attempt
- Username admin: 3 failed attempts
- Username root: 1 failed attempt

## Security Observation

The IP address 192.168.1.10 and username admin reached the threshold of three failed login attempts.

Repeated failed login attempts may indicate password guessing activity. Further investigation would be required to confirm suspicious behaviour.

## Skills Practiced

- Python file handling
- String processing
- Counter module
- Authentication log analysis
- Basic security monitoring
- Identifying suspicious login patterns

## Disclaimer

This practical uses fictional sample logs for educational purposes.
