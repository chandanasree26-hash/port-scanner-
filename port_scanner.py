import socket

target=input("IP address:")
start_port=int(input("start port:"))
end_port=int(input("end port:"))
print("scanning.." , target)
for port in range(start_port,end_port+1):
   s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
   s.settimeout(1)
   result=s.connect_ex((target,port))

   if result==0:
      print(port,"is open")

   s.close()