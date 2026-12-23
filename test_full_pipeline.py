import cv2
from lane_detection import detect_lane
from controller import calculate_control
from motor_protocol import make_packet

cap = cv2.VideoCapture("input.mp4")
total = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    result, error = detect_lane(frame)
    wheel, speed = calculate_control(error)
    packet = make_packet(wheel, speed)

    assert len(packet) == 16
    assert packet[14] == (
        packet[9] ^ packet[10] ^ packet[11]
    )

    if error is None:
        assert speed == 0
        assert packet == make_packet(0, 0)

    total += 1

cap.release()

print("FINAL STOP:", make_packet(0, 0).hex())
print("Frames tested:", total)
print("FULL PIPELINE PASSED")
