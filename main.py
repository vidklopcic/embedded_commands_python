import argparse
from commands.command import Command, command_mapping
import socket
import handlers

parser = argparse.ArgumentParser(description='Embedded commands client.')
parser.add_argument('host', type=str, help='host address (eg. "0.0.0.0")')
parser.add_argument('port', type=int, help='port number (eg. 8080)')
args = parser.parse_args()

print(f'connecting to {args.host}:{args.port}')
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((args.host, args.port))
server_socket.listen(1)

client_socket, addr = server_socket.accept()
print('connected')

Command.set_socket(client_socket)

try:
    command_position = 0
    command = Command()


    def reset():
        global command_position, command
        if command.is_valid():
            handler = command_mapping.get(command.group, {}).get(command.id, None)
            if handler:
                handler(command)
            else:
                print('----- got unhandled valid command -----')
                print(command)

        command = Command()
        command_position = 0


    while True:
        if command_position == Command.CMD_POS_0_TYPE:
            byte = client_socket.recv(1)[0]
            if byte != Command.READ and byte != Command.WRITE:
                reset()
                continue
            command.type = byte
        elif command_position == Command.CMD_POS_1_GROUP:
            byte = client_socket.recv(1)[0]
            command.group = byte
        elif command_position == Command.CMD_POS_2_ID:
            byte = client_socket.recv(1)[0]
            command.id = byte
        elif command_position == Command.CMD_POS_3_PAYLOAD_LEN:
            byte = client_socket.recv(1)[0]
            command.payload_len = byte
        elif not command.payload:
            while len(command.payload) < command.payload_len:
                command.payload += client_socket.recv(command.payload_len - len(command.payload))
        else:
            command.crc = client_socket.recv(1)[0] | client_socket.recv(1)[0] << 8
            reset()
            continue
        command_position += 1
finally:
    print('closing serial')
    client_socket.close()
