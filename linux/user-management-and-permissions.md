
# Linux User Management and File Permissions

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)

## 1. User Management

Created a new Linux user named `testuser`.

Command:
```bash
sudo adduser testuser
```

Verified the user:
```bash
id testuser
```

The `id` command displays the user's UID, primary GID and group memberships.

## 2. Group Management

Created a group named `securityteam`.

```bash
sudo groupadd securityteam
```

Added `testuser` to the group:

```bash
sudo usermod -aG securityteam testuser
```

Verified group membership:

```bash
id testuser
getent group securityteam
```

## 3. File Ownership

Created a test file:

```bash
touch ownership-test.txt
```

Changed its owner:

```bash
sudo chown testuser ownership-test.txt
```

Verified ownership:

```bash
ls -l ownership-test.txt
```

The file owner changed from `mufeeda` to `testuser`.

## 4. File Permissions

Changed file permissions:

```bash
sudo chmod 600 ownership-test.txt
```

Permission breakdown:
- Owner: Read and write
- Group: No access
- Others: No access

## 5. Directory Permissions

Created a shared directory:

```bash
sudo mkdir /tmp/security-lab
sudo chown mufeeda:securityteam /tmp/security-lab
sudo chmod 770 /tmp/security-lab
```

Permission breakdown:
- Owner: Read, write and execute
- Group: Read, write and execute
- Others: No access

## 6. Group-Based Access Control

Switched to `testuser` and tested access to the shared directory.

```bash
su - testuser
cd /tmp/security-lab
touch testuser-file.txt
```

The user could create a file because they belonged to the `securityteam` group.

## 7. Setgid Permission

Enabled the setgid bit:

```bash
sudo chmod 2770 /tmp/security-lab
```

Created another file as `testuser`:

```bash
touch group-test.txt
```

Verified ownership:

```bash
ls -l group-test.txt
```

The new file inherited the `securityteam` group.

## Key Learning Outcomes

- Linux user creation and management
- Linux group creation and membership
- File ownership using `chown`
- File permissions using `chmod`
- Directory access control
- Group-based permissions
- Setgid inheritance

## Practical Progress

- [x] Created a test user
- [x] Created a security group
- [x] Added a user to a group
- [x] Changed file ownership
- [x] Practised file permissions
- [x] Tested access restrictions
- [x] Configured a shared directory
- [x] Practised setgid inheritance
