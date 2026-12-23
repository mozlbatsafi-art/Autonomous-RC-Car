import cv2
import numpy as np
import subprocess
import threading
import imageio_ffmpeg
import camera_udp
from lane_detection import detect_lane
from controller import calculate_control

def preview():
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    process = subprocess.Popen([
        ffmpeg,
        "-loglevel", "error",
        "-f", "h264",
        "-probesize", "32768",
        "-analyzeduration", "0",
        "-i", "pipe:0",
        "-vf", "scale=640:360",
        "-f", "rawvideo",
        "-pix_fmt", "bgr24",
        "pipe:1"
    ], stdin=subprocess.PIPE,
       stdout=subprocess.PIPE)

    def receive():
        try:
            camera_udp.capture_video(process.stdin.write)
        finally:
            process.stdin.close()

    worker = threading.Thread(target=receive)
    worker.start()

    count = 0

    while True:
        data = process.stdout.read(640 * 360 * 3)

        if len(data) != 640 * 360 * 3:
            break

        frame = np.frombuffer(data, dtype=np.uint8)
        frame = frame.reshape((360, 640, 3))

        frame = cv2.resize(frame, (848, 478))
        result, error = detect_lane(frame)
        wheel, speed = calculate_control(error)

        cv2.putText(result, f"Wheel: {wheel:.1f}",
                    (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.putText(result, f"Speed: {speed:.1f}%",
                    (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.putText(result, "TEST MODE",
                    (20, 160), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 255), 2)

        cv2.imshow("RC Car Stream", result)
        cv2.waitKey(1)
        count += 1

    worker.join()
    process.wait()
    cv2.destroyAllWindows()

    print("Displayed frames:", count)
