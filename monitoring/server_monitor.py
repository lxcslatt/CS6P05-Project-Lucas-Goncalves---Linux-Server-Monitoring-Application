import psutil  # type: ignore


def get_cpu_usage():
	cpu_usage = psutil.cpu_percent(interval=1)
	return cpu_usage


def get_ram_usage():
	ram_usage = psutil.virtual_memory()
	return ram_usage.percent



if __name__ == "__main__":
	cpu = get_cpu_usage()
	ram = get_ram_usage()

	print(f"CPU Usage: {cpu}%")
	print(f"RAM Usage: {ram}%")