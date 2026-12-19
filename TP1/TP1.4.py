#! /usr/bin/python3



from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np
# from pynput import keyboard

show_images = False

# def on_press(key):
#     global stop
#     if key == keyboard.Key.q:
#         stop = True
#         return False # Stop listener

# listener = keyboard.Listener(on_press=on_press)
# listener.start()


my_confs = np.array([(640,480), (1296,972),(1920,1080),(2592,1944)])

nb_confs = my_confs.shape[0]
current_conf = my_confs[0]


print("Current conf : ", current_conf)
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": current_conf,"format": "RGB888"})
picam2.configure(config)
picam2.start()
time.sleep(2)

start_time = time.time()
cpt = 0
print ("Démarrage de la capture 30s, press 'q' to stop")

while (time.time() < start_time + 30) :
    image = picam2.capture_array()
    cpt += 1
    if show_images:
        cv.imshow("Capture #" + str(cpt), image)
        key = cv.waitKey(1) & 0xFF
        if (key == ord("q")):
            break
end_time = time.time()
picam2.stop()
picam2.close()
duree = end_time - start_time
print("Durée de la capture : ", int(duree))
print("Nbre d'images capturées : ", cpt)
if (duree > 0):
    print("Fréquence : ", cpt / duree, " HZ")

# cv.waitKey(0)
# cv.destroyAllWindows()