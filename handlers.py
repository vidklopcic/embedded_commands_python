from commands.command import Command, command
from data.device_status import DeviceStatusData


class Commands:
    ping = Command(group=0x01, id=0x01, type=Command.WRITE)
    status = Command(group=0x01, id=0x02, type=Command.WRITE)
    error = Command(group=0x01, id=0xFE, type=Command.WRITE)


@command(Commands.status.group, Commands.status.id)
def on_device_status(command: Command):
    status = DeviceStatusData(command.payload)
    print(status)


@command(Commands.error.group, Commands.error.id)
def on_error(command: Command):
    print('ERROR:', command.payload.decode(encoding='ASCII'))