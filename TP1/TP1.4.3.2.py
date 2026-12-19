#! /usr/bin/python3

# Forçage du temps d'acquisition

from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np
# from pynput import keyboard

show_images = True

my_confs = np.array([(640,480), (1296,972),(1920,1080),(2592,1944)])

nb_confs = my_confs.shape[0]
current_conf = my_confs[2]
duration_limits = [(66667,66667),(33333,33333),(16667,16667)]

for i in range(len(duration_limits)):
    print("Current conf : ", current_conf)
    print("Current duration limit : ", duration_limits[i])
    picam2 = Picamera2()
    config = picam2.create_preview_configuration(main={"size": current_conf,"format": "RGB888"})
    picam2.configure(config)
    picam2.set_controls({
        "FrameDurationLimits": duration_limits[i]
    })
    picam2.start()
    time.sleep(2)

    start_time = time.perf_counter()
    cpt = 0
    print ("Démarrage de la capture 30s, press 'q' to stop")

    while (time.perf_counter() < start_time + 30) :
        image = picam2.capture_array()
        cpt += 1
        if show_images:
            cv.imshow("Capture", image)
            key = cv.waitKey(1) & 0xFF
            if (key == ord("q")):
                break
    end_capture_time = time.perf_counter()

    metadata = picam2.capture_metadata()
    print("Metadata : ",metadata)
    #print("Camera_configuration : ", picam2.camera_configuration())
    print("Camera_controls : ", picam2.camera_controls["FrameDurationLimits"])

    picam2.stop()
    end_stop_time = time.perf_counter()

    picam2.close()
    end_close_time = time.perf_counter()

    duree_capture = end_capture_time - start_time
    duree_stop = end_stop_time - end_capture_time
    duree_close = end_close_time - end_stop_time

    print(f"Durée de la capture : {duree_capture:.3f} s")
    print(f"Durée du picam2.stop() : {duree_stop:.3f} s")
    print(f"Durée du picam2.close() : {duree_close:.3f} s")
    print("Nbre d'images capturées : ", cpt)
    if (duree_capture > 0):
        freq = cpt / duree_capture
        print(f"Fréquence : {freq:.2f} HZ")


    cv.destroyAllWindows()
    print("\n=================================\n")

