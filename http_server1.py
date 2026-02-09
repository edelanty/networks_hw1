""""
Evan Delanty
Professor MacIssac
Computer Networks
2/8/26

This is a simple HTTP web server.
"""

from socket import *
import sys
import os
import time

serverPort = 0 # Holds the port specified when running the program
MIN_ARGV = 2 # Used to check if they entered an argument when running the program: 2 because sys.argv[0] always holds the file name
MIN_PORT_NUM = 1024 # Used to check if they entered a port number smaller than this
listening = True # Flag for when to exit the listening stage
requestType = "" # Holds the GET string
requestFile = "" # Holds the file name string
requestVersion = "" # Holds the HTTP version string
statusCode = 0 # Holds the status code when sending back file
statusMessage = "" # Holds the status message when sending back file
error403Flag = False # Flag for if the file isn't an .htm or .html
file403 = "error_403.html" # Used to send 403 error file
file404 = "error_404.html" # Used to send 404 error file

# Error handling for if they don't specify a port number
if len(sys.argv) < MIN_ARGV:
    print("Please specify a port when executing this file (e.g. python3 http_server1.py [port])")
    sys.exit(1)

serverPort = int(sys.argv[1])

# Error handling for if they don't specify a port number >= 1024
if serverPort < MIN_PORT_NUM:
    print("Please enter a port number greater than or equal to " + str(MIN_PORT_NUM))
    sys.exit(1)

# Create a TCP socket and listen for connections
# SOCK_STREAM specifies TCP
acceptSocket = socket(AF_INET, SOCK_STREAM)
acceptSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

# Bind the socket to serverPort 
acceptSocket.bind(('', serverPort))

# Start listening on the socket
acceptSocket.listen(1)

# Closes TCP socket and exits the program
def closeAndExit():
    connectionSocket.close()
    sys.exit(1)

# Forms and sends an HTTP response
def sendResponse(connectionSocket, requestVersion, statusCode, statusMessage, fileContent, contentType):
    # time code from https://www.w3resource.com/python-exercises/date-time-exercise/python-date-time-exercise-29.php#:~:text=Python%20Code:%20%23%20Import%20the%20gmtime,11:51:07%20AM%20IST
    # reqVers.strip() for formatting due to the \r\n appended
    httpResponse = requestVersion + " " + str(statusCode) + " " + statusMessage + "\nDate: " + time.strftime("%a, %d %b %Y %H:%M:%S GMT", time.gmtime()) + "\nServer: localhost\nAccept-Ranges: bytes\nContent-Length: " + str(len(fileContent)) + "\nContent-Type: text/" + contentType + "\n\n" + fileContent + "\n\n"
    connectionSocket.send(httpResponse.encode())

while listening:
    # Look for connections to accept and create a new socket
    connectionSocket, addr = acceptSocket.accept()

    # Read the http request
    httpRequest = connectionSocket.recv(1024).decode()
    print(httpRequest)

    # Parsing: GET /hello_world.html HTTP/1.0
    # First split GET, /hello_world.html, HTTP/1.0 by the ' '
    splitted = httpRequest.split(' ')
    requestType, requestFile, requestVersion = splitted[0], splitted[1], splitted[2]

    # Check if the file exists and if it's a .htm or .html
    # Do this by splitting the request file by '.' and checking if the second part is "htm" or "html"
    splittedRequestFile = requestFile.split('.')
    if splittedRequestFile[1] != "htm" and splittedRequestFile[1] != "html":
        error403Flag = True

    requestFile = requestFile[1:] # 1:'' means the new string will start at the second index, removing the /
    
    # os.path.isfile source - https://stackoverflow.com/a/82836
    # Posted by Paul, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-02-08, License - CC BY-SA 4.0
    if os.path.isfile(requestFile):
        # First open the file and copy it's content
        file = open(requestFile)
        fileContent = file.read()
        
        # Send OK code back
        statusCode = 200
        statusMessage = "OK"

        sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, fileContent, splittedRequestFile[1])

        file.close()

        listening = False
    else: # Send an error response
        if error403Flag: # 403
            file = open(file403)
            fileContent = file.read()
            
            # Send Forbidden
            statusCode = 403
            statusMessage = "Forbidden"

            sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, fileContent, "html")

            file.close()

            listening = False
        else: # 404
            file = open(file404)
            fileContent = file.read()
            
            # Send Forbidden
            statusCode = 404
            statusMessage = "Not Found"

            sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, fileContent, "html")

            file.close()

            listening = False

    # Close the socket
    closeAndExit()
