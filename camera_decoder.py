
import struct

streams = {}

with open("car_capture2.pcap", "rb") as file:

    file.read(24)

    while True:

        header = file.read(16)

        if len(header) < 16:
            break

        _, _, length, _ = struct.unpack("<IIII", header)
        packet = file.read(length)

        if len(packet) < 42:
            continue

        if packet[12:14] != b"\x08\x00":
            continue

        ip = packet[14:]
        ihl = (ip[0] & 15) * 4

        if ip[9] != 17:
            continue

        port = struct.unpack_from("!H", ip, ihl)[0]
        data = ip[ihl + 8:]

        if data[:4] != b"\xc6\x6c\xa5\x5a":
            continue

        if len(data) < 32:
            continue

        size, number, timestamp, _, count, index, offset, length = \
            struct.unpack_from("<IIIIHHII", data, 4)

        stream = streams.setdefault(port, {})
        frame = stream.setdefault((number, size, timestamp, count), {})
        frame[offset] = data[32:32 + length]

frames = max(streams.values(), key=len)

saved = 0

with open("camera_test.h264", "wb") as output:

    for (_, size, _, count), parts in frames.items():

        raw = b"".join(parts[k] for k in sorted(parts))

        if len(raw) == size and len(parts) == count:

            if saved == 0 and not raw.startswith(b"\x00\x00\x00\x01\x67"):
                continue

            output.write(raw)
            saved += 1

print("Video saved")
print("Video units:", saved)

