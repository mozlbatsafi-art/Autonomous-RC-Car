
import cv2

from lane_detection import detect_lane
from controller import calculate_control
from vehicle_controller import VehicleController


def main():

    car = VehicleController()

    cap = cv2.VideoCapture("input.mp4")

    if not cap.isOpened():
        print("Cannot open video")
        return

    try:

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            result, error = detect_lane(frame)

            wheel, speed = calculate_control(error)

            if error is None:
                car.stop()
            else:
                car.send_command(wheel, speed)

            cv2.putText(result, f"Wheel: {wheel:.1f}",
                        (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

            cv2.putText(result, f"Speed: {speed:.1f}%",
                        (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

            cv2.imshow("Autonomous Driving - Test Mode", result)

            if cv2.waitKey(30) == 27:
                break

    finally:

        car.stop()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

