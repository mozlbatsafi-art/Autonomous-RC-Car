import av
import sys
from fractions import Fraction
from safe_motor import SafeMotor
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
        packet_in = av.Packet(raw)
        packet_in.pts = packet_in.dts = int(time.monotonic()*1000)
        packet_in.time_base = Fraction(1, 1000)
        for decoded in decoder.decode(packet_in):
            if decoded.pts is None or decoded.time_base is None:
                continue
            stamp = float(decoded.pts * decoded.time_base)
            frame = decoded.to_ndarray(format="bgr24")

            if frames.full():
                try:
                    frames.get_nowait()
                except queue.Empty:
                    pass

            frames.put_nowait((frame, stamp))

    try:
        camera_udp.capture_video(on_frame)
    finally:
        finished.set()

threading.Thread(target=receive, daemon=True).start()

count = 0
good = 0
motor = SafeMotor() if "--bench" in sys.argv else None

try:
    while not finished.is_set():
        try:
            frame, stamp = frames.get(timeout=0.1)
        except queue.Empty:
            continue

        frame = cv2.resize(frame, (848, 478))

        result, error = detect_lane(frame)
        wheel, speed = calculate_control(error)

        
        age = time.monotonic() - stamp
        if error is None or not 0 <= age < 0.2:
            wheel, speed = 0, 0
            good = 0
        else:
            good += 1

        speed = min(70, speed)
        wheel = max(-20, min(20, wheel))

        if motor:
            motor.update(wheel, speed, stamp)

        print(f"Local frame age: {age*1000:.1f} ms")
        packet = make_packet(wheel, speed)

        cv2.putText(result, f"Wheel: {wheel:.1f}",
                    (20, 80), 0, 1, (0, 255, 0), 2)

        cv2.putText(result, f"Speed: {speed:.1f}%",
                    (20, 120), 0, 1, (0, 255, 0), 2)

        cv2.putText(result, "BENCH - SPACE TO ARM" if motor else "TEST MODE",
                    (20, 160), 0, 1, (0, 255, 255), 2)

        print("Packet:", packet.hex())

        cv2.imshow("Autonomous RC Car", result)
        count += 1

        
        key = cv2.waitKey(1)
        if key == 32 and motor and good >= 3:
            print("SPACE ACCEPTED", flush=True)
            motor.arm()
        if key == 27:
            break


finally:
    if motor:
        motor.close()
    cv2.destroyAllWindows()
    print("Frames processed:", count)
