# networks_hw1
Created a basic and dynamic web server using TCP sockets in Python for Computer Networks.

## How to run:

### http_server1.py:

1. In one terminal, run the server:
```bash
   python3 http_server1.py [port number >= 1024]
```

2. Test using either method:
   
   **Method 1 - Telnet:**
   - In a different terminal, establish a telnet connection:
```bash
     telnet localhost [same port number]
```
   - Inside the telnet connection, send an HTTP request:
```
     GET /hello_world.html HTTP/1.0
```
   
   **Method 2 - Web Browser:**
   - Open your browser and navigate to:
```
     http://localhost:8000/hello_world.html
```

### http_server2.py:

1. In one terminal, run the server:
```bash
   python3 http_server2.py [port number >= 1024]
```
   Example: `python3 http_server2.py 8000`

2. Test using either method:
   
   **Method 1 - Telnet:**
   - In a different terminal, establish a telnet connection:
```bash
     telnet localhost [same port number]
```
   - Inside the telnet connection, send a multiplication request:
```
     GET /product?a=.5&b=5&c=1
```
   
   **Method 2 - Web Browser:**
   - Open your browser and navigate to:
```
     http://localhost:8000/product?a=.5&b=5&c=1
```