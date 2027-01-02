# Project 1: Building a Better The A1200 Controller


## The Idea?
For Christmas 2026, I bought myself TheA1200, a 1:1 scale replica of the Commodore Amiga 1200.
Typically I don't buy emulation consoles or computers. After all, it is rather easy to emulate retro machines with even a Raspberry Pi or an old laptop. 

> Yes, I bought the SNES Mini and the PlayStation, but I sold them on after a few months because I could already emulate them on my Raspberry Pi 4.

So why did I buy into this one?

**The Amiga community.**

I've been on the periphery of the Amiga community for many years. Emulating a plethora of machines on many different computers. I've seen the community adapt, adopt and improvise new tech to support the now retro Amiga machines. The same community has done the same for The A1200.

So far I have seen:

- Connecting a real floppy drive via USB and a "Catweasel" card.
- Using TheA1200 as a USB keyboard.
- Unlocking thousands of games via Amiga Game Selector.
- Adding Wi-Fi connectivity and BBS.

## Get to The Point Les!

[![Building a new #TheA1200 USB joystick](https://img.youtube.com/vi/VFApqb6Z7oA/hqdefault.jpg)](https://www.youtube.com/watch?v=VFApqb6Z7oA)

Ok! The bundled controller is good, but when I had an Amiga I used a joystick. So, I made my own.

## The Idea?

## The Hardware

| Product name | URL | Price (31/12/2026) |
|---|---|---|
| Junction Box, IP65 Electrical Enclosure 200x120x56mm | https://www.amazon.co.uk/dp/B08NT4XV68 | £10.45 |
| 2 x Black Bat Tops | https://www.amazon.co.uk/dp/B0812Z7X47 | £8.29|
| 2 x Acid Green Bat Tops | https://www.amazon.co.uk/dp/B08NT4XV68 | £7.19 |
| Pimoroni Tiny 2040 | https://shop.pimoroni.com/products/tiny-2350 | £7.80 |
| Mini Arcade Buttons | https://shop.pimoroni.com/products/mini-arcade-buttons | £1.50 each |
| Bigger Arcade Buttons | https://shop.pimoroni.com/products/colourful-arcade-buttons | £1.50 each |

Note: I used an old Tiny 2040, but they are no longer in stock. a Tiny 2350 has been substituted and should work in exactly the same way.

### Building The Joystick

**The Template**
![The template that I created in Inkscape to make sure the buttons were in the right place](Images/Inkscape.png)
Measure twice, screw up once...right? 

I created a template in Inkscape, based on the measurements of the case lid. I neglected to take into consideration that the lid sits on a thicker section of wall present on the case bottom. It also extended out enough to ruin my first hole. I made the hole bigger, and the cover seems to hide my mistake.
[Download the template](Assets/template.svg)


## The Software

I am using [CircuitPython](https://circuitpython.org/board/pimoroni_tiny2040/) for the Tiny 2040.
CircuitPython can emulate a USB controller with relative ease, making it the ideal way to create your own controllers. Something that I have done on a few occassions.

### Details of How The Code Works

1. **We start by importing a series of modules (pre-written Python code) that enable extra functionality:**
   - **Struct:** A built-in module that turns Python numbers into raw bytes laid out in a fixed format.
   - **Time:** Used to control how often the code scans for button presses.
   - **Board:** The software interface to enable access and control of the GPIO.
   - **Digitalio:** A module that makes working with the GPIO much easier.
   - **USB_hid:** A module to create Human Interface Devices (HID) like game controllers, mice and keyboards in CircuitPython.

    ``` python
    import struct
    import time
    import board
    import digitalio
    import usb_hid
    ```

2. **Create a `list` of `tuples` that contain the direction controls.** Each tuple has the direction, GPIO pin, and the minimum and maximum values for an axes. The digital direction pad on The A1200 controller sends X and Y values when pressed, but it is a digital pad...weird.

    ``` python
    directions = [
        ("UP",    board.GP0,    0, -127),
        ("DOWN",  board.GP1,    0,  127),
        ("LEFT",  board.GP2, -127,    0),
        ("RIGHT", board.GP3,  127,    0),
    ]
    ```
3. **Create a `list` of `tuples` for the lettered buttons and for `MENU` and `HOME`.** These are true digital buttons, and so we only need to specify their name, GPIO reference and the button number.

    ``` python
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
    ```

## Complete Code Listing

**This is to be tested!**

``` python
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
```