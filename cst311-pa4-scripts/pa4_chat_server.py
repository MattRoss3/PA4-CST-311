#!env python

"""Chat server for CST311 Programming Assignment 3"""
__author__ = "Team Matt"
__credits__ = [
  "Matthew Ross"
]


import socket as s
import time
import threading

# Configure logging
import logging
logging.basicConfig()
log = logging.getLogger(__name__)
log.setLevel(logging.DEBUG)
client_list=[]
message_list=[]

#handles each of the connections
def conn1(connection_socket, id, server):
    #checks to see if there are any pending messages and if so sends each message to new client
    if len(message_list)!=0:
        for m in message_list:
            connection_socket.send(m.encode('UTF-8'))
    #continues to listen for messages from a client then immediately sends it to the other clients connected
    while True:
        message=connection_socket.recv(1024)
        #concatenates recieved message with client name and sends it to opposite client
        decoded_message=message.decode('UTF-8')
        final_message=id+": "+decoded_message
        #checks to see how many clients are connected if only one is connected stores messages in list rather than sending
        if len(client_list)==1:
            if (decoded_message=="bye"):
                final_message=final_message+ "\nOther client has disconnected from Server"
                message_list.append(final_message)
                break
            message_list.append("\n"+final_message)
            #breaks the infinite loop and ends this thread
        #checks to see if message says bye and concatenates dissconnected message to send
        elif (decoded_message=="bye"):
            final_message=final_message+ "\nOther client has disconnected from Server"
            for client in client_list:
                if connection_socket!=client:
                    client.send(final_message.encode('UTF-8'))
            client_list.remove(connection_socket)
            #breaks the infinite loop and ends this thread
            break
        else:
            #sends message to other connections to the server from the client_list list
            for client in client_list:
                if connection_socket!=client:
                    client.send(final_message.encode('UTF-8'))

def main():
    #create socket
    server_socket = s.socket(s.AF_INET,s.SOCK_STREAM)
    server_socket.bind(('10.0.2.3',12000))
    log.info("Listening on port"+ str(12000))
    server_socket.listen(2)
    #sets up clientID
    client_id='X'
        #allows for two connections and then waits for thread to close
    for i in range(3):
        connection_socket, address = server_socket.accept()
        #recieves username value from client after connection is secured
        username=connection_socket.recv(1024)
        decodeuser= username.decode('UTF-8')
        #checks to see if an appropriate value is assigned if not assigns value to user
        if decodeuser==" ":
            client_name="Client "+client_id
            client_id=chr(ord(client_id)+1)
        else:
            client_name=decodeuser
        start_up="Welcome to the Chat room! Please type what you would like to send."
        connection_socket.send(start_up.encode('UTF-8'))
        log.info("Connected to client at"+ str(address))
        #after connection to client is secured the client is sent to its own thread
        client_list.append(connection_socket)
        thread=threading.Thread(target=conn1, args=(connection_socket,client_name, server_socket))
        thread.start()
    
        
    
    
if __name__ == "__main__":
  main()
