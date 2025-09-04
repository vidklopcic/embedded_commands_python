# Embedded Commands Python

A Python client for communicating with embedded devices using a custom binary command protocol over TCP sockets.

## Overview

This project implements a TCP server that listens for connections from embedded devices and processes binary commands using a structured protocol. It supports command parsing, CRC validation, and extensible command handlers.

## Features

- TCP socket server for embedded device communication
- Binary command protocol with CRC validation
- Extensible command handler system
- Device status monitoring
- Error handling and reporting

## Protocol Structure

Commands follow a binary structure:
- **Type** (1 byte): READ or WRITE operation
- **Group** (1 byte): Command group identifier
- **ID** (1 byte): Specific command identifier
- **Payload Length** (1 byte): Length of payload data
- **Payload** (variable): Command data
- **CRC** (2 bytes): Checksum for validation

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Start the server by specifying host and port:

```bash
python main.py <host> <port>
```

Example:
```bash
python main.py 0.0.0.0 8080
```

## Project Structure

- `main.py` - Main server application and command processing loop
- `handlers.py` - Command handlers and protocol definitions
- `commands/` - Command processing and CRC utilities
- `data/` - Data structures for device communication
- `requirements.txt` - Python dependencies

## Supported Commands

Currently implemented commands:
- **Ping** (Group: 0x01, ID: 0x01) - Basic connectivity test
- **Status** (Group: 0x01, ID: 0x02) - Device status reporting
- **Error** (Group: 0x01, ID: 0xFE) - Error message handling

## Sending Commands

To send commands to the connected device, simply call the `.send()` method on any command instance. The socket is automatically set using `Command.set_socket(client_socket)` when a client connects.

```python
from handlers import Commands

# Send a ping command
Commands.ping.send()

# Send a status request  
Commands.status.send()
```

The `.send()` method will automatically:
- Use the socket configured via `Command.set_socket()`
- Format the command according to the binary protocol
- Calculate and append the CRC checksum
- Send the complete command over the TCP connection

## Adding New Commands

1. Define the command in `handlers.py` using the `Commands` class
2. Create a handler function decorated with `@command(group, id)`
3. The handler will automatically be registered in the command mapping

## Dependencies

- `pycryptodome` - Cryptographic functions
- `pyserial` - Serial communication utilities