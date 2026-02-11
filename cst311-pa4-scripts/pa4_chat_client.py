#!env python

"""Chat client for CST311 Programming Assignment 3"""
__author__ = "Team Matt"
__credits__ = [
  "Matthew Ross"
]

# Import statements
import socket as s
import threading

# Configure logging
import logging
logging.basicConfig()
log = logging.getLogger(__name__)
log.setLevel(logging.DEBUG)
# Set global variables
server_name = '10.0.2.3'
server_port = 12000

#thread for sending messages
def message_send(socket):
    while True:
        #takes user input and sends it to server
        user_input = input()
        socket.send(user_input.encode())
        #if the user sends bye the socket is closed and returns to main
        if(user_input=="bye"):
            socket.close()
            break
#thread for recieving and displaying messages
def message_recieve(socket):
    while True:
        #recieves message from server and displays it
        server_response = socket.recv(1024)
        print(server_response.decode('UTF-8'))
#method to ask for username and if it is empty change username to send to server
def username(socket):
    username=input("Enter usernmae or press enter: ")
    if username=="":
        username=" "
    #send username to server for decoding
    socket.send(username.encode('UTF-8'))

def main():
  # Create socket
    client_socket = s.socket(s.AF_INET, s.SOCK_STREAM)
  
    try:
    # Establish TCP connection
        client_socket.connect((server_name,server_port))
    except Exception as e:
        log.exception(e)
        log.error("***Advice:***")
        if isinstance(e, s.gaierror):
            log.error("\tCheck that server_name and server_port are set correctly.")
        else:
            log.error("\tNo specific advice, please contact teaching staff and include text of error and code.")
        exit(8)
    #after socket is created call username method to create username
    username(client_socket)
    #send same socket connection to the recieving and sending ports
    t1=threading.Thread(target=message_send, args=(client_socket,))
    #recieving port is a deamon so that when sending socket ends the program will also end
    t2=threading.Thread(target=message_recieve, args=(client_socket,),daemon=True)
    t1.start()
    t2.start()
    #waits for the sending thread to close before continuing
    t1.join()

# This helps shield code from running when we import the module
if __name__ == "__main__":
  main()
