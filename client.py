import socket

HEADER=64
PORT=9090
FORMAT='utf-8'
DISCONNECTED_MSG = '!DISCONNECTED'
SERVER = socket.gethostbyname(socket.gethostname())
ADDR=(SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)


def send(msg):
    message = msg.encode(FORMAT)
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT)
    send_length+= b' ' * (HEADER - len(send_length))
    client.send(send_length)
    client.send(message)
    print(client.recv(2048).decode(FORMAT))

def handle_request():
    print('[A]. SEND MESSAGE.')
    print('[B]. RETRIEVE  ALL MESSAGE.')
    print('[C]. RETRIEVE SPECIFIC MESSAGE (Specify Index: )')
    print('[D]. CLOSE CONNECTION.')

    request_number = 0
    while request_number!='D':    
        request_number = input("Enter the option (Eg: 1) : ")
        if(request_number == 'A'):
            msg = input("Enter the message : ")
            send(msg)
        if(request_number == 'B'):
                send('GETALLDATA')
        elif(request_number == 'C'):
                data_offset = input("Enter the offet : ")
                send(data_offset)

    if request_number == 'D':
        send('!Disconnect')
handle_request()



