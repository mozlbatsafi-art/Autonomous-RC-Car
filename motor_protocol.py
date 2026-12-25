# Protocol reference:
# github.com/lcgamboa/WL-Tech-FPV-CAR-6405

def make_packet(wheel, speed):
    wheel = max(-30, min(30, wheel))
    speed = max(0, min(100, speed))

    if speed == 0:
        wheel = 0

    steering = 128 + round(wheel * 45 / 30)
    throttle = 128 + round(speed * 30 / 100)
    trim = 128

    checksum = steering ^ throttle ^ trim

    header = bytes.fromhex("ca47d5000800000066")

    packet = header + bytes([
        steering,
        throttle,
        trim,
        0,
        0,
        checksum,
        153
    ])

    return packet


if __name__ == "__main__":
    commands = [
        ("Forward", 0, 40),
        ("Right", 15, 30),
        ("Left", -15, 30),
        ("Stop", 0, 0)
    ]

    for name, wheel, speed in commands:
        packet = make_packet(wheel, speed)

        print(name)
        print("Packet:", packet.hex())
        print("Bytes:", len(packet))
        print("--------------------")
