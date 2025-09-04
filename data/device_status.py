import struct


class DeviceStatusData:
    def __init__(self, data: bytes):
        pos = 0
        self.gps_n_satellites = struct.unpack_from("<B", data, pos)[0]
        pos += 1
        self.gps_has_fix = struct.unpack_from("<?", data, pos)[0]
        pos += 1
        self.swap_ln = struct.unpack_from("<?", data, pos)[0]
        pos += 1
        self.time_is_synced = struct.unpack_from("<?", data, pos)[0]
        pos += 1
        self.time_sync_seconds = struct.unpack_from("<H", data, pos)[0]
        pos += 2
        self.time_sync_seconds_total = struct.unpack_from("<H", data, pos)[0]
        pos += 2
        self.battery = struct.unpack_from("<H", data, pos)[0]
        pos += 2

    def __str__(self):
        return f"DeviceStatusData(gps satellites: {self.gps_n_satellites}, gps fix: {self.gps_has_fix}, swap LN: {self.swap_ln}, time synced: {self.time_is_synced}, time sync sec: {self.time_sync_seconds}s, time sync sec total: {self.time_sync_seconds_total}s, battery: {self.battery})"
