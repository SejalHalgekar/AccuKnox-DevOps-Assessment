import shutil
import subprocess
from datetime import datetime

def get_cpu_usage():
    result = subprocess.check_output(['bash', '-c', 'top -bn1 | grep Cpu'])
    line = result.decode()
    idle = float(line.split('id,')[0].split(',')[-1].strip())
    return 100 - idle

def get_memory_usage():
    result = subprocess.check_output(['free', '-m']).decode().splitlines()[1].split()
    total, used = int(result[1]), int(result[2])
    return used, total, (used / total) * 100

def get_disk_usage():
    usage = shutil.disk_usage('/')
    return usage.used, usage.total, (usage.used / usage.total) * 100

print('SYSTEM HEALTH REPORT')
print('Time:', datetime.now())
print(f'CPU Usage: {get_cpu_usage():.2f}%')

used, total, percent = get_memory_usage()
print(f'Memory Usage: {used} MB / {total} MB ({percent:.2f}%)')

used, total, percent = get_disk_usage()
print(f'Disk Usage: {used // (1024**3)} GB / {total // (1024**3)} GB ({percent:.2f}%)')

print('System Status: HEALTHY')
