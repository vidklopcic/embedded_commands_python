import socket

from serial import Serial
import struct
from typing import Optional
from .crc import crc16

command_mapping = {
}

_command_socket: Optional[socket.SocketType] = None


class Command:
    CMD_POS_0_TYPE = 0
    CMD_POS_1_GROUP = 1
    CMD_POS_2_ID = 2
    CMD_POS_3_PAYLOAD_LEN = 3
    CMD_POS_4_PAYLOAD_START = 4
    READ = ord('?')
    WRITE = ord('!')
    WRITE_EXTENDED = ord('#')

    def __init__(self, group=None, id=None, payload_len=None, payload=b'', type=None, crc=0xffff):
        self.group: Optional[int] = group
        self.id: Optional[int] = id
        self.payload_len: Optional[int] = payload_len
        self.payload: bytes = payload
        self.type: Optional[int] = type
        self.crc: int = crc

    def is_valid(self):
        try:
            return self.crc == crc16(bytearray([self.type, self.group, self.id, self.payload_len]) + self.payload)
        except:
            return False

    def serialize(self):
        command = bytearray()
        command.append(self.type)
        command.append(self.group)
        command.append(self.id)
        if self.type == Command.WRITE_EXTENDED:
            command.append(0)
            command += struct.pack('Q', len(self.payload) + 8)
        else:
            command.append(len(self.payload))
        command += self.payload
        crc = crc16(command)
        command.append(crc & 0xFF)
        command.append(crc >> 8)
        return command

    def send(self):
        assert _command_socket is not None
        _command_socket.send(self.serialize())

    @staticmethod
    def set_socket(socket):
        global _command_socket
        _command_socket = socket

    def get_payload_len(self):
        if self.type == self.WRITE_EXTENDED and self.payload_len == 0:
            return struct.unpack('Q', self.payload[:8])
        else:
            return self.payload_len

    def __str__(self):
        return '''group = {}
id = {}
payload_len = {}
payload = {}
type = {}
crc = {}'''.format(self.group, self.id, self.payload_len, list(self.payload), self.type, self.crc)


def command(group: int, id: int):
    def _wrapper(handler):
        if not command_mapping.get(group):
            command_mapping[group] = {}
        command_mapping[group][id] = handler
        return handler

    return _wrapper
