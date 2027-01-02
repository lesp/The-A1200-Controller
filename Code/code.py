import struct
import time
import board
import digitalio
import usb_hid

directions = [
    ("UP",    board.GP0,    0, -127),
    ("DOWN",  board.GP1,    0,  127),
    ("LEFT",  board.GP2, -127,    0),
    ("RIGHT", board.GP3,  127,    0),
]

buttons = [
    ("X",    board.GP4,  3),
    ("Y",    board.GP5,  0),
    ("A",    board.GP6,  2),
    ("B",    board.GP7,  1),
    ("L",    board.GP26, 4),
    ("R",    board.GP27, 5),
    ("MENU", board.GP28, 6),
    ("HOME", board.GP29, 5),
]

controls = directions + buttons

gamepad = usb_hid.devices[0]


def send(pressed):
    bits = 0
    x = 0
    y = 0
    for control in pressed:
        if control in buttons:
            name, pin, number = control
            bits = bits | (1 << number)
        else:
            name, pin, move_x, move_y = control
            x = x + move_x
            y = y + move_y
    gamepad.send_report(struct.pack("<Hbb", bits, x, y))


def main():
    inputs = []
    for control in controls:
        button = digitalio.DigitalInOut(control[1])
        button.switch_to_input(pull=digitalio.Pull.UP)
        inputs.append(button)

    last = []

    while True:
        pressed = []
        for control, button in zip(controls, inputs):
            if not button.value:
                pressed.append(control)

        if pressed != last:
            for control in pressed:
                if control not in last:
                    print(control[0], "pressed")
            send(pressed)
            last = pressed

        time.sleep(0.02)


main()