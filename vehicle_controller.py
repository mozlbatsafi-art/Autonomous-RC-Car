
import math


class VehicleController:

    def __init__(self):

        self.ip = "172.16.11.1"
        self.wheel = 0
        self.speed = 0

    def send_command(self, wheel, speed):

        if not math.isfinite(wheel) or not math.isfinite(speed):
            self.stop()
            return

        self.wheel = max(-30, min(30, wheel))
        self.speed = max(0, min(100, speed))

        print("TEST MODE")
        print("Car IP:", self.ip)
        print("Wheel:", self.wheel)
        print("Speed:", self.speed)
        print("--------------------")

    def stop(self):

        self.wheel = 0
        self.speed = 0

        print("STOP COMMAND")


def main():

    car = VehicleController()

    car.send_command(0, 40)
    car.send_command(15, 30)
    car.send_command(-15, 30)

    car.stop()


if __name__ == "__main__":
    main()

