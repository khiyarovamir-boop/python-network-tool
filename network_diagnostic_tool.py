import socket
import subprocess

def ScanPort(host, port):
	s = socket.socket()
	s.settimeout(1)
	result = s.connect_ex((host, port))
	s.close()
	return result == 0

def GetLocalIp():
	hostname = socket.gethostname()
	hostip = socket.gethostbyname(hostname)
	return hostip

def PingHost(host):
	result = subprocess.run(
		["ping", "-n", "1", host],
		stdout=subprocess.PIPE,           # this is just to hide the ping stuff in the terminal :)
		stderr=subprocess.PIPE
	)
	return result.returncode == 0

def main():
	while True:
		print("1. show my IP")
		print("2. ping a host")
		print("3. scan port")
		print("99. exit")
		choice = input("select an option: ")
		if choice == "1":
			host = GetLocalIp() 
			print(host)
		elif choice == "2":
			uhost = input("who are we pingin son: ") 
			if PingHost(uhost) == True:
				print("pinged successfully :)")
			else:
				print("couldnt ping :(")
		elif choice == "3":
			ports_input = input("which ports (seperate by space homie)?: ")
			ports_list = ports_input.split()
			host = input("which IP?: ")
			for port in ports_list:
				try:
					x = ScanPort(host, int(port))
					if x:
						print("port's open:", port)
					else:
						print("port's closed:", port)
				except:
					print("invalid port:", port)
		elif choice == "99":
			print("byee!! :)")
			break
		
if __name__ == "__main__":
    main()