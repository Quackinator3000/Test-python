import math

diameter = 25
RPM = 300
speed = 0
rate = 0
speed = 0

while True:
    circ = diameter * 3.14
    circ = circ / 12
    rate = circ * RPM
    rate = rate * 60     
    speed = rate / 5280
    print(f"speed = {speed} at size {diameter}")
    diameter = diameter + 1
    if diameter == 40:
        break