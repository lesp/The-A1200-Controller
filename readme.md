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

I am using [CircuitPython](https://circuitpython.org/board/pimoroni_tiny2040/) for the Tiny 2040 as it can emulate a USB controller with relative ease.