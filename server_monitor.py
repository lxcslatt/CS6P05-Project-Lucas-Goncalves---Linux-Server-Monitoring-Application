import psutil

def get_cpu_usage():
	print(f"CPU Usage : {psutil.cpu_percent(interval=1)}%")


get_cpu_usage()