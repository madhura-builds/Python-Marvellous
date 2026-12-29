import platform
import psutil

print("Processor: ",platform.processor())
print("Architechture: ",platform.machine())
print("Physical cores: ",psutil.cpu_count(logical=False))
print("Logical cores: ",psutil.cpu_count(logical=True))