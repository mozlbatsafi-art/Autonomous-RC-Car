
def calculate_control(error):

    if error is None:
        return 0, 0

    kp = 0.3

    wheel = error * kp

    wheel = max(-30, min(30, wheel))

    speed = max(40, 70 - 3 * abs(wheel))

    return wheel, speed


def main():

    errors = [-100, -50, 0, 50, 100, None]

    for error in errors:

        wheel, speed = calculate_control(error)

        print("Lane Error:", error)
        print("Wheel:", wheel)
        print("Speed:", speed)
        print("--------------------")


if __name__ == "__main__":
    main()

