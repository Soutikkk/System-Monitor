import os
import sys
import time
import argparse
import logging
from datetime import datetime

# Check and import required libraries
try:
    import psutil
except ImportError:
    print("Error: 'psutil' library is missing. Install it using: pip install psutil")
    sys.exit(1)

try:
    import colorama
    from colorama import Fore, Style
    colorama.init(autoreset=True)
except ImportError:
    print("Error: 'colorama' library is missing. Install it using: pip install colorama")
    sys.exit(1)

try:
    import tkinter as tk
    from tkinter import ttk
    TKINTER_AVAILABLE = True
except ImportError:
    TKINTER_AVAILABLE = False


# Setup Logging Setup
logging.basicConfig(
    filename='system_monitor.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

def get_cpu_usage():
    """Returns CPU usage as a percentage."""
    return psutil.cpu_percent(interval=None)

def get_ram_usage():
    """Returns RAM usage details."""
    ram = psutil.virtual_memory()
    return {
        'percent': ram.percent,
        'used_gb': ram.used / (1024 ** 3),
        'total_gb': ram.total / (1024 ** 3)
    }

def get_disk_usage():
    """Returns Disk usage details for the main partition."""
    path = "C:\\" if os.name == 'nt' else "/"
    disk = psutil.disk_usage(path)
    return {
        'percent': disk.percent,
        'used_gb': disk.used / (1024 ** 3),
        'total_gb': disk.total / (1024 ** 3)
    }

def get_network_usage():
    """Returns total network usage in MB."""
    net = psutil.net_io_counters()
    return {
        'sent_mb': net.bytes_sent / (1024 ** 2),
        'recv_mb': net.bytes_recv / (1024 ** 2)
    }

def create_ascii_bar(percent, length=20):
    """Generates an ASCII progress bar with colors based on severity."""
    filled_length = int(length * percent // 100)
    bar = '█' * filled_length + '-' * (length - filled_length)
    
    if percent < 50:
        color = Fore.GREEN
    elif percent < 80:
        color = Fore.YELLOW
    else:
        color = Fore.RED
        
    return f"[{color}{bar}{Style.RESET_ALL}]"

def log_data(cpu, ram, disk, net):
    """Log the stats to a file."""
    log_msg = (f"CPU: {cpu}% | RAM: {ram['percent']}% | "
               f"Disk: {disk['percent']}% | Net Sent: {net['sent_mb']:.2f}MB, Net Recv: {net['recv_mb']:.2f}MB")
    logging.info(log_msg)

def run_cli_mode(refresh_rate):
    """Runs the Command Line Interface (CLI) monitor loop."""
    print("Starting CLI System Monitor...")
    # Prime cpu_percent to get a valid reading on first iteration
    get_cpu_usage()
    time.sleep(0.1)
    
    try:
        while True:
            # Gather metrics
            cpu = get_cpu_usage()
            ram = get_ram_usage()
            disk = get_disk_usage()
            net = get_network_usage()
            
            # Log the stats silently
            log_data(cpu, ram, disk, net)
            
            # Clear console for live-update effect
            os.system('cls' if os.name == 'nt' else 'clear')
            
            # Display Dashboard
            print(f"{Fore.CYAN}{Style.BRIGHT}=== Live System Monitor ==={Style.RESET_ALL}")
            print("Tip: Run 'python system_monitor.py --gui' for a graphical interface!")
            print("Press Ctrl+C to exit.\n")
            
            print(f"CPU:  {create_ascii_bar(cpu)} {cpu:>5.1f}%")
            print(f"RAM:  {create_ascii_bar(ram['percent'])} {ram['percent']:>5.1f}% ({ram['used_gb']:>4.1f}GB / {ram['total_gb']:>4.1f}GB)")
            print(f"Disk: {create_ascii_bar(disk['percent'])} {disk['percent']:>5.1f}% ({disk['used_gb']:>4.1f}GB / {disk['total_gb']:>4.1f}GB)")
            print(f"Net:  Sent {net['sent_mb']:.1f} MB | Recv {net['recv_mb']:.1f} MB")
            print("\n------------------------------------------------------------")
            
            time.sleep(refresh_rate)
            
    except KeyboardInterrupt:
        print("\nExiting System Monitor. Have a great day!")

class SystemMonitorGUI:
    """A simple but responsive Tkinter GUI Dashboard."""
    
    def __init__(self, root, refresh_rate):
        self.root = root
        self.refresh_rate = int(refresh_rate * 1000)
        self.root.title("System Monitor Dashboard")
        self.root.geometry("450x400")
        self.root.configure(padx=25, pady=25)
        
        style = ttk.Style()
        style.theme_use('clam')
        
        # --- CPU Widget ---
        self.cpu_label = tk.Label(root, text="CPU Usage: 0%", font=("Segoe UI", 12, "bold"))
        self.cpu_label.pack(anchor="w", pady=(0, 5))
        self.cpu_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.cpu_bar.pack(pady=(0, 15))
        
        # --- RAM Widget ---
        self.ram_label = tk.Label(root, text="RAM Usage: 0%", font=("Segoe UI", 12, "bold"))
        self.ram_label.pack(anchor="w", pady=(0, 5))
        self.ram_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.ram_bar.pack(pady=(0, 15))

        # --- Disk Widget ---
        self.disk_label = tk.Label(root, text="Disk Usage: 0%", font=("Segoe UI", 12, "bold"))
        self.disk_label.pack(anchor="w", pady=(0, 5))
        self.disk_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
        self.disk_bar.pack(pady=(0, 15))

        # --- Network Widget ---
        self.net_frame = tk.Frame(root)
        self.net_frame.pack(fill="x", pady=(10, 0))
        self.net_label = tk.Label(self.net_frame, text="Network Traffic (Total Since Boot)", font=("Segoe UI", 12, "bold"))
        self.net_label.pack(anchor="w")
        self.net_stats = tk.Label(self.net_frame, text="Sent: 0 MB | Recv: 0 MB", font=("Segoe UI", 10))
        self.net_stats.pack(anchor="w", pady=(5, 0))

        # Prime the values
        get_cpu_usage()
        
        # Start the update loop
        self.update_stats()

    def update_stats(self):
        """Fetches the latest stats and updates UI elements."""
        cpu = get_cpu_usage()
        ram = get_ram_usage()
        disk = get_disk_usage()
        net = get_network_usage()
        
        # Log secretly while GUI runs
        log_data(cpu, ram, disk, net)

        # Update Labels and Progress Bars
        self.cpu_label.config(text=f"CPU Usage: {cpu}%")
        self.cpu_bar["value"] = cpu

        self.ram_label.config(text=f"RAM Usage: {ram['percent']}% ({ram['used_gb']:.1f} GB / {ram['total_gb']:.1f} GB)")
        self.ram_bar["value"] = ram['percent']

        self.disk_label.config(text=f"Disk Usage: {disk['percent']}% ({disk['used_gb']:.1f} GB / {disk['total_gb']:.1f} GB)")
        self.disk_bar["value"] = disk['percent']

        self.net_stats.config(text=f"Sent: {net['sent_mb']:.2f} MB  |  Recv: {net['recv_mb']:.2f} MB")

        # Schedule the next cyclic update
        self.root.after(self.refresh_rate, self.update_stats)

def main():
    parser = argparse.ArgumentParser(description="System Monitor (CPU, RAM, Disk, Network)")
    parser.add_argument('--gui', action='store_true', help="Launch the Graphical User Interface")
    parser.add_argument('--rate', type=float, default=1.0, help="Refresh rate in seconds (default: 1.0)")
    args = parser.parse_args()

    print(f"Initializing System Monitor... Data will be logged to 'system_monitor.log'\n")
    
    if args.gui:
        if not TKINTER_AVAILABLE:
            print(f"{Fore.RED}Error: tkinter is not available. Falling back to CLI mode.{Style.RESET_ALL} (Press Ctrl+C to stop)")
            time.sleep(2)
            run_cli_mode(args.rate)
        else:
            root = tk.Tk()
            app = SystemMonitorGUI(root, args.rate)
            root.mainloop()
    else:
        run_cli_mode(args.rate)

if __name__ == "__main__":
    main()
