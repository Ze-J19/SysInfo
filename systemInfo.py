#get on hand your system info 

import platform
import psutil

print("="*51)
print("💻  INFORMATION SYSTEM  💻".center(50))
print("="*51)

print("OS: ", platform.system())
print("Version release: ", platform.release())
print("CPU: ", platform.processor())
print("Cores: ", psutil.cpu_count())
print("RAM: ", round(psutil.virtual_memory().total/1024**3,2), "GB")
print("Disk: ", round(psutil.disk_usage('/').total/1024**3,2), "GB")

#Source code: the Dev Enthousiaste. 🥃💻