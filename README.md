# Port Scanner

# ⚠️ DISCLAIMER: ALL OF THE CODE HERE IS MINE

> [!IMPORTANT]
> **I wrote every line of Python in this project myself. AI did not code it for me.**
>
> AI only helped with this README, the setup files and the upload to GitHub. It wrote none of the code.

A simple TCP port scanner I wrote to learn how port scanning works. It tries to connect to every port in a range and prints the ones that accept.

It needs Python 3 and nothing else.

## Usage

```
python main.py --host 127.0.0.1
```

| Option | What it does | Default |
|---|---|---|
| `--host` | Address to scan (required) | |
| `--start` | First port | 1 |
| `--end` | Last port | 1024 |

To scan only ports 8000 to 8100:

```
python main.py --host 127.0.0.1 --start 8000 --end 8100
```

Example output:

```
127.0.0.1
Open port:  8080
```

## How it works

Each port gets its own thread, which tries to open a TCP connection and gives up after half a second. If the connection succeeds, the port is open.

## Limits

- It scans TCP only.
- Ports can print out of order, because the threads finish at different times.
- A very large range starts a very large number of threads, so scan in smaller ranges.

Only scan machines you own or have permission to test.
