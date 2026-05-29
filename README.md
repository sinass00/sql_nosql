# Group 12 – Lernplattform
## ISE 2026S – Milestone 2

## How to start

```bash
unzip Group12_MS2.zip -d Group12_MS2
cd Group12_MS2
docker compose up --build
```
Open **http://localhost:3000**

## Stop
```bash
docker compose down
```

## Services
| Service | Port (host) |
|---------|-------------|
| webapp  | 3000 ✅     |
| mariadb | not exposed |
| mongodb | not exposed |
