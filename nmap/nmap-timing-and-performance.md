# Nmap Timing and Performance Optimization

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2
- Tool: Nmap 7.98
- Target: 127.0.0.1 (localhost)

## 1. Introduction

Nmap provides timing templates to control the speed and aggressiveness of network scans.

The timing templates range from `-T0` (Paranoid) to `-T5` (Insane).

## 2. Practical Experiments

### Baseline Scan

Command:
```bash
nmap 127.0.0.1
```

Observation:
- Host was up.
- All 1000 scanned TCP ports were closed.
- Scan completed in 0.02 seconds.

### Polite Scan

Command:
```bash
nmap -T2 127.0.0.1
```

Observation:
- Host was up.
- All 1000 scanned TCP ports were closed.
- One completed scan took 0.02 seconds.

### Normal Scan

Command:
```bash
nmap -T3 127.0.0.1
```

Note: `-T3` is Nmap's default timing template. The baseline scan used this default.

### Aggressive Scan

Command:
```bash
nmap -T4 127.0.0.1
```

Observation:
- Host was up.
- All 1000 scanned TCP ports were closed.
- Scan completed in 0.02 seconds.

### Insane Scan

Command:
```bash
nmap -T5 127.0.0.1
```

Observation:
- Host was up.
- All 1000 scanned TCP ports were closed.
- Scan completed in 0.03 seconds.

## 3. Results

| Scan | Timing Template | Duration |
|---|---|---|
| Baseline | Default (-T3) | 0.02 seconds |
| Polite | -T2 | 0.02 seconds |
| Aggressive | -T4 | 0.02 seconds |
| Insane | -T5 | 0.03 seconds |

## 4. Understanding Timing Templates

- `-T0`: Paranoid – extremely slow.
- `-T1`: Sneaky – very slow.
- `-T2`: Polite – reduces network impact.
- `-T3`: Normal – default timing.
- `-T4`: Aggressive – faster scanning on reliable networks.
- `-T5`: Insane – very aggressive and may reduce accuracy.

## 5. Observations

All completed scans took approximately 0.02–0.03 seconds.

The scans were performed against localhost, which responds very quickly. Therefore, this experiment did not demonstrate a meaningful speed difference between timing templates.

## 6. Cybersecurity Relevance

Security professionals select Nmap timing options according to network conditions, scanning requirements, and the potential impact on target systems.

Aggressive timing should be used carefully and only with proper authorization.

## 7. Conclusion

This practical demonstrated how Nmap timing templates can control scan behaviour.

I learned that faster timing settings do not necessarily produce noticeably faster results, especially when scanning localhost.
