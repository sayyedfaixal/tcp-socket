import socket
import threading

HEADER=64
PORT = 9090
FORMAT='utf-8'
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
DISCONNECTED_MSG = '!Disconnect'
GET_ALL_DATA = 'GETALLDATA'
GLOBAL_DATA = []
GET_DATA_WITH_OFFSET = 'GETDATAWITHOFFSET'


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def publish_data(data):
    GLOBAL_DATA.append(data)
    print(f"[GLOBAL DATA : ] {GLOBAL_DATA}")


def handle_client(connection, address):
    print(f"[NEW CLIENT : ] {address} connected...")

    connected = True
    while connected:
        msg_length = connection.recv(HEADER).decode(FORMAT)
        if msg_length:               
            msg_length = int(msg_length)
            msg = connection.recv(msg_length).decode(FORMAT)

            if msg==DISCONNECTED_MSG:
                connected = False
                break

            elif msg==GET_ALL_DATA:
                if(GLOBAL_DATA):
                    result = ''
                    for item in GLOBAL_DATA:
                        result+=item
                    connection.send(f"{item}\t".encode(FORMAT))

            elif msg.isnumeric():
                print('Inside Numerice Offset ')
                if(GLOBAL_DATA[int(msg)]):
                    connection.send(GLOBAL_DATA[int(msg)].encode(FORMAT))
                else:
                    connection.send("INVALID OFFSET".encode(FORMAT))
            else:
                publish_data(msg)

            connection.send("\nMSG received".encode(FORMAT))
            print(f"[{address}] {msg}")
    connection.close()



def start():
    server.listen()
    print(f"[LISTENING : ] Server is listening on {SERVER}...")
    while True:
        connection, address = server.accept()
        thread = threading.Thread(target=handle_client, args=(connection, address))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count()-1}")



print(f"[STARTING : ] server is starting....")
start()