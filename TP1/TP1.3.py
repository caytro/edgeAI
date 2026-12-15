#! /usr/bin/python3



from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np
import sys


#  useful resources

# picam2 = Picamera2()
# config = picam2.create_preview_configuration(main={"size": (640,480),"format": "RGB888"})
# picam2.configure(config)
# picam2.start()
# picam2.stop()
# image = picam2.capture_array()


picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640,480),"format": "RGB888"})
picam2.configure(config)
picam2.start()
time.sleep(2)
image = picam2.capture_array()


shape = image.shape
print("Spape : ",shape)

first_element = image[0,0,0]
print("First element : ", first_element)
dt = np.dtype(first_element)
print("dataType : ", dt)
nb = image.nbytes
print("Size in memory :", nb)
picam2.stop()
picam2.close()

result = cv.imwrite("first_test.jpg", image)

if not result :
    print("Error while recording image")
cv.imshow("First test", image)
cv.waitKey(0)
cv.destroyAllWindows()