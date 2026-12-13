import socket
import platform
import psutil
import time


# ============================================================
# Project 1 - Linux System Monitor
# ============================================================


# Part 1:
# Get basic information about the computer.
# We get the hostname, operating system, OS version, and architecture.

def show_system_info():
    print("\n========== SYSTEM INFORMATION ==========")

    hostname = socket.gethostname()

    print(f"Hostname: {hostname}")
    print(f"Operating System: {platform.system()}")
    print(f"OS Version: {platform.release()}")
    print(f"Architecture: {platform.machine()}")


# Part 2:
# Monitor CPU usage.
# We check how much of the CPU is currently being used.

def show_cpu_usage():
    print("\n========== CPU USAGE ==========")

    cpu_usage = psutil.cpu_percent(interval=1)

    print(f"CPU Usage: {cpu_usage}%")


# Part 3:
# Monitor memory (RAM) usage.
# We check how much RAM is being used and how much is available.

def show_memory():
    print("\n========== MEMORY ==========")

    memory = psutil.virtual_memory()

    print(f"Total Memory: {memory.total / (1024 ** 3):.2f} GB")
    print(f"Used Memory: {memory.used / (1024 ** 3):.2f} GB")
    print(f"Available Memory: {memory.available / (1024 ** 3):.2f} GB")
    print(f"Memory Usage: {memory.percent}%")


# Part 4:
# Monitor disk usage.
# We check how much storage space is being used and available.

def show_disk_usage():
    print("\n========== DISK USAGE ==========")

    disk = psutil.disk_usage("/")

    print(f"Total Disk Space: {disk.total / (1024 ** 3):.2f} GB")
    print(f"Used Disk Space: {disk.used / (1024 ** 3):.2f} GB")
    print(f"Free Disk Space: {disk.free / (1024 ** 3):.2f} GB")
    print(f"Disk Usage: {disk.percent}%")


# Part 5:
# Monitor network information.
# We check the computer's network interfaces and addresses.

def show_network_interfaces():
    print("\n========== NETWORK INTERFACES ==========")

    network_interfaces = psutil.net_if_addrs()

    for interface, addresses in network_interfaces.items():
        print(f"Interface: {interface}")

        for address in addresses:
            print(f"  Address: {address.address}")


# Part 6:
# Monitor network traffic.
# We check how much data has been sent and received.

def show_network_traffic():
    print("\n========== NETWORK TRAFFIC ==========")

    network_stats = psutil.net_io_counters()

    print(f"Data Sent: {network_stats.bytes_sent / (1024 ** 2):.2f} MB")
    print(f"Data Received: {network_stats.bytes_recv / (1024 ** 2):.2f} MB")


# Part 7:
# Monitor running processes.
# We show the top 10 processes using the most memory.

def show_processes():
    print("\n========== TOP 10 PROCESSES (BY MEMORY) ==========")

    processes = []

    for process in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            processes.append(process.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda p: p["memory_percent"] or 0, reverse=True)

    for info in processes[:10]:
        print(f"PID: {info['pid']} | Name: {info['name']} | Memory: {(info['memory_percent'] or 0):.1f}%")


# Part 8:
# Monitor CPU core information.
# We check how many physical and logical CPU cores are available.

def show_cpu_cores():
    print("\n========== CPU CORES ==========")

    physical_cores = psutil.cpu_count(logical=False)
    logical_cores = psutil.cpu_count(logical=True)

    print(f"Physical CPU Cores: {physical_cores}")
    print(f"Logical CPU Cores: {logical_cores}")


# Part 9:
# Monitor CPU frequency.
# We check the current, minimum, and maximum CPU speed.

def show_cpu_frequency():
    print("\n========== CPU FREQUENCY ==========")

    cpu_frequency = psutil.cpu_freq()

    if cpu_frequency:
        print(f"Current CPU Frequency: {cpu_frequency.current:.2f} MHz")
        print(f"Minimum CPU Frequency: {cpu_frequency.min:.2f} MHz")
        print(f"Maximum CPU Frequency: {cpu_frequency.max:.2f} MHz")
    else:
        print("CPU frequency information is not available.")


# Part 10:
# Monitor system uptime.
# We check how long the computer has been running.

def show_uptime():
    print("\n========== SYSTEM UPTIME ==========")

    boot_time = psutil.boot_time()
    current_time = time.time()

    uptime_seconds = current_time - boot_time

    days = int(uptime_seconds // 86400)
    hours = int((uptime_seconds % 86400) // 3600)
    minutes = int((uptime_seconds % 3600) // 60)

    print(f"System Uptime: {days} days, {hours} hours, {minutes} minutes")


# Part 11:
# Monitor battery information.
# We check the battery percentage and charging status.

def show_battery():
    print("\n========== BATTERY ==========")

    battery = psutil.sensors_battery()

    if battery:
        print(f"Battery Percentage: {battery.percent}%")

        if battery.power_plugged:
            print("Power Status: Plugged In")
        else:
            print("Power Status: On Battery")

    else:
        print("Battery information is not available.")


# Part 12:
# Monitor system temperatures.
# We check temperatures reported by the operating system.
# Temperature information may not be available on every system.

def show_temperature():
    print("\n========== TEMPERATURE ==========")

    try:
        temperatures = psutil.sensors_temperatures()

        if temperatures:
            for sensor, readings in temperatures.items():
                print(f"Temperature Sensor: {sensor}")

                for reading in readings:
                    label = reading.label if reading.label else "Sensor"
                    print(f"  {label}: {reading.current}°C")

        else:
            print("Temperature information is not available on this system.")

    except Exception:
        print("Temperature monitoring is not supported on this system.")


# Part 13:
# Monitor disk activity.
# We check how much data has been read and written.

def show_disk_activity():
    print("\n========== DISK ACTIVITY ==========")

    disk_io = psutil.disk_io_counters()

    if disk_io:
        print(f"Data Read: {disk_io.read_bytes / (1024 ** 2):.2f} MB")
        print(f"Data Written: {disk_io.write_bytes / (1024 ** 2):.2f} MB")

    else:
        print("Disk activity information is not available.")


# ============================================================
# Complete System Report
# ============================================================

def show_full_report():
    print("\n")
    print("=" * 60)
    print("         LINUX SYSTEM MONITOR")
    print("=" * 60)

    show_system_info()
    show_cpu_usage()
    show_cpu_cores()
    show_cpu_frequency()
    show_memory()
    show_disk_usage()
    show_disk_activity()
    show_network_interfaces()
    show_network_traffic()
    show_processes()
    show_uptime()
    show_battery()
    show_temperature()

    print("\n" + "=" * 60)
    print("             REPORT COMPLETE")
    print("=" * 60)


# ============================================================
# Main Menu
# ============================================================

def show_menu():
    while True:
        print("\n")
        print("=" * 40)
        print("        LINUX SYSTEM MONITOR")
        print("=" * 40)

        print("1. System Information")
        print("2. CPU Information")
        print("3. Memory Information")
        print("4. Disk Information")
        print("5. Network Information")
        print("6. Running Processes")
        print("7. Battery Information")
        print("8. Temperature Information")
        print("9. Full System Report")
        print("10. Refresh Full Report")
        print("0. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            show_system_info()

        elif choice == "2":
            show_cpu_usage()
            show_cpu_cores()
            show_cpu_frequency()

        elif choice == "3":
            show_memory()

        elif choice == "4":
            show_disk_usage()
            show_disk_activity()

        elif choice == "5":
            show_network_interfaces()
            show_network_traffic()

        elif choice == "6":
            show_processes()

        elif choice == "7":
            show_battery()

        elif choice == "8":
            show_temperature()

        elif choice == "9":
            show_full_report()

        elif choice == "10":
            print("\nRefreshing system information...")
            time.sleep(1)
            show_full_report()

        elif choice == "0":
            print("\nExiting Linux System Monitor...")
            break

        else:
            print("\nInvalid option. Please choose a number from the menu.")


# ============================================================
# Start the Program
# ============================================================

if __name__ == "__main__":
    print("Project 1 - Linux System Monitor")
    print("--------------------------------------")
    print("System monitor starting...")

    show_menu()
