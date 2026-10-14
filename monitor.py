# Part 1:

import socket

import platform

print("J's Project 1 - Linux System Monitor")
print("--------------------------------------")
print("System monitor starting...")


hostname = socket.gethostname()

print(f"Hostname: {hostname}")


print(f"Operating System: {platform.system()}")
print(f"OS Version: {platform.release()}")
print(f"Architecture: {platform.machine()}")
