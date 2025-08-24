import os 

ips = ["8.8.8.8", "1.1.1.1"]

for ip in ips:
	response = os.system(f"ping -c 2 {ip} > /dev/null 2>&1")
	if response == 0:
		print(f"{ip} is reachable ")
	else:
		print(f"{ip} is not reachable ")