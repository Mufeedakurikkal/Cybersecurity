from collections import Counter

failed_attempts = 0
successful_logins = 0
failed_ips = Counter()
failed_users = Counter()

with open("sample_auth.log", "r") as file:
    for line in file:
        if "FAILED LOGIN" in line:
            failed_attempts += 1

            ip = line.split("ip=")[1].strip()
            user = line.split("user=")[1].split()[0]

            failed_ips[ip] += 1
            failed_users[user] += 1

        elif "SUCCESS LOGIN" in line:
            successful_logins += 1

print("===== SECURITY LOG ANALYSIS =====")
print("Failed login attempts:", failed_attempts)
print("Successful logins:", successful_logins)

print("\nFailed attempts by IP address:")

for ip, count in failed_ips.items():
    print(ip, ":", count)

print("\nFailed attempts by username:")

for user, count in failed_users.items():
    print(user, ":", count)

print("\nSuspicious IP addresses (3 or more failed attempts):")

for ip, count in failed_ips.items():
    if count >= 3:
        print(ip, ":", count, "failed attempts")
print("\nSuspicious usernames (3 or more failed attempts):")

for user, count in failed_users.items():
    if count >= 3:
        print(user, ":", count, "failed attempts")
