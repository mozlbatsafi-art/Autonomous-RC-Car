import av
import cv2
import time
import threading
import queue
import camera_udp

from lane_detection import detect_lane
from controller import calculate_control
from motor_protocol import make_packet

frames = queue.Queue(maxsize=1)
finished = threading.Event()

def receive():
    decoder = av.CodecContext.create("h264", "r")
    decoder.thread_count = 1

    def on_frame(raw):
        for decoded in decoder.decode(av.Packet(raw)):
            frame = decoded.to_ndarray(format="bgr24")

            if frames.full():
                try:
                    frames.get_nowait()
                except queue.Empty:
                    pass

            frames.put_nowait(frame)

    try:
        camera_udp.capture_video(on_frame)
    finally:
        finished.set()

threading.Thread(target=receive, daemon=True).start()

count = 0

try:
    while not finished.is_set() or not frames.empty():
        try:
            frame = frames.get(timeout=0.1)
        except queue.Empty:
            continue

        frame = cv2.resize(frame, (848, 478))

        result, error = detect_lane(frame)
        wheel, speed = calculate_control(error)

        packet = make_packet(wheel, speed)

        cv2.putText(result, f"Wheel: {wheel:.1f}",
                    (20, 80), 0, 1, (0, 255, 0), 2)

        cv2.putText(result, f"Speed: {speed:.1f}%",
                    (20, 120), 0, 1, (0, 255, 0), 2)

        cv2.putText(result, "AUTONOMOUS - TEST MODE",
                    (20, 160), 0, 1, (0, 255, 255), 2)

        print("Packet:", packet.hex())

        cv2.imshow("Autonomous RC Car", result)
        count += 1

        if cv2.waitKey(1) == 27:
            break

finally:
    cv2.destroyAllWindows()
    print("Frames processed:", count)
