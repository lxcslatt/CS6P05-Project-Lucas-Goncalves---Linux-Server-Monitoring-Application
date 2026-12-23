import psutil

def get_cpu_usage():
	cpu_usage = psutil.cpu_percent(interval=1)
	return cpu_usage

if __name__ == "__main__":
	cpu = get_cpu_usage()
	print(f"CPU Usage: {cpu}%")