""""
Evan Delanty
Professor MacIssac
Computer Networks
2/8/26

This is a dynamic web server for solving multiplication via query parameters.
"""

import json
from socket import *
import sys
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
    print("Please specify a port when executing this file (e.g. python3 http_server2.py [port])")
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
def sendResponse(connectionSocket, requestVersion, statusCode, statusMessage, responseBody):
    # time code from https://www.w3resource.com/python-exercises/date-time-exercise/python-date-time-exercise-29.php#:~:text=Python%20Code:%20%23%20Import%20the%20gmtime,11:51:07%20AM%20IST
    # reqVers.strip() for formatting due to the \r\n appended
    httpResponse = requestVersion + " " + str(statusCode) + " " + statusMessage + "\nDate: " + time.strftime("%a, %d %b %Y %H:%M:%S GMT", time.gmtime()) + "\nServer: localhost\nAccept-Ranges: bytes\nContent-Length: " + str(len(responseBody)) + "\nContent-Type: application/json" + "\n\n" + responseBody + "\n\n"
    connectionSocket.send(httpResponse.encode())

# Sends a bad request response
def sendBadRequestResponse():
    # Send 400 Bad Request
    statusCode = 400
    statusMessage = "Bad Request"

    # Create JSON response
    response = { "error": str(statusCode) + " " + statusMessage }
    jsonResponse = json.dumps(response) # W3 Schools

    sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, jsonResponse)
    closeAndExit()

while listening:
    # Look for connections to accept and create a new socket
    connectionSocket, addr = acceptSocket.accept()

    # Read the http request
    httpRequest = connectionSocket.recv(1024).decode()
    print(httpRequest)

    # Parsing: GET /product?a=12&b=60&another=0.5
    # First split GET and /product?a=12&b=60&another=0.5 by ' '
    splitted = httpRequest.split(' ')
    requestType, queryString = splitted[0], splitted[1]
    
    # First check to see if there is a ?
    if '?' not in queryString:
        sendBadRequestResponse()

    # Parsing: /product?a=12&b=60&another=0.5
    # Second split /product and a=12&b=60&another=0.5 by '?'
    splitted = queryString.split('?')
    queryOperation, queryParameters = splitted[0], splitted[1]

    # If there is a ? but nothing after send a bad request
    if not queryParameters or queryParameters == "":
        sendBadRequestResponse()

    # Parsing: a=12&b=60&another=0.5
    # Third split a=12, b=60, another=0.5 by '&'
    parameters = queryParameters.split('&')

    # Parsing: a=12, b=60, another=0.5
    # Fourth split a, 12. b, 60. another, 0.5 by '='
    operands = [] # Need a list to keep track of our operands
    
    for param in parameters:
        splitted = param.split('=')
        try:
            operands.append(float(splitted[1])) # Variable names don't matter, just save the numbers as floats
        except: # If there's an error appending a float("string") that's a bad request
            sendBadRequestResponse()

    # Check if /product was requested
    if queryOperation != "/product":
        # Send 404 Not Found
        statusCode = 404
        statusMessage = "Not Found"

        # Create empty JSON response
        response = { "operation": "none", "operands": [], "result": 0.0 }
        jsonResponse = json.dumps(response) # W3 Schools

        sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, jsonResponse)
        closeAndExit()

    # If no problems with the request, do the math
    result = 1.0 # Accumulator
    for operand in operands:
        result *= operand

    statusCode = 200
    statusMessage = "OK"

    # Create JSON response
    queryOperation = queryOperation[1:] # Remove the / from product

    # Make sure there's no errors regarding infinity with JSON
    if result == float('inf'):
        response = { "operation": queryOperation, "operands": operands, "result": "inf" }
    elif result == float('-inf'):
        response = { "operation": queryOperation, "operands": operands, "result": "-inf" }
    else:
        response = { "operation": queryOperation, "operands": operands, "result": result }

    jsonResponse = json.dumps(response)

    sendResponse(connectionSocket, "HTTP/1.0", statusCode, statusMessage, jsonResponse)
    closeAndExit()
