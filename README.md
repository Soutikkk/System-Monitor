# System Monitor

A modular, efficient, and beginner-friendly system monitor application in Python. This tool tracks CPU, RAM, Disk, and Network usage in real-time. It features both a clean Command Line Interface (CLI) with ASCII progress bars and color-coded output, and a simple Graphical User Interface (GUI) built with Tkinter.

![System Monitor Screenshot](screenshot.png)

## Features

- **Real-Time Tracking**: Monitor CPU and RAM usage live.
- **Disk & Network Metrics**: Track disk space and network sent/received data.
- **Dual Interfaces**: Choose between a lightweight CLI mode or a graphical dashboard (GUI).
- **Background Logging**: System metrics are quietly logged to `system_monitor.log` for future analysis.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Soutikkk/System-Monitor.git
   cd System-Monitor
   ```

2. **Install requirements:**
   Make sure you have Python installed. Then run:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### CLI Mode (Default)
Run the script directly to see the colorful console dashboard:
```bash
python system_monitor.py
```

### GUI Mode
Launch the application with a window containing progress bars:
```bash
python system_monitor.py --gui
```

### Options
- `--gui`: Launch the Graphical User Interface.
- `--rate`: Set the refresh rate in seconds (default is 1.0).
  ```bash
  python system_monitor.py --rate 2.5
  ```
