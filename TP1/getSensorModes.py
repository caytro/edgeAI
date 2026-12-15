#! /usr/bin/python3



from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np

from picamera2 import Picamera2

picam2 = Picamera2()

for mode in picam2.sensor_modes:
    print(mode)

picam2.close()