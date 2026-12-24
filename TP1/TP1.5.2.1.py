#! /usr/bin/python3

# Forçage du temps d'acquisition

from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np
import sys
from statistics import fmean, mean, median, pstdev

show_images = False

t0 = 0
t1 = 0

def appendDuration(phase):
    global t1

    now = time.perf_counter()
    durations[phase].append(now - t1)
    t1 = now

my_confs = np.array([(640,480), (1296,972),(1920,1080),(2592,1944)])

nb_confs = my_confs.shape[0]
current_conf = my_confs[0]

duration_limits = [66667,33333,16667]
current_duration_limit = duration_limits[2] # 60 FPS
print("Current conf : ", current_conf)
print("Current duration limit : ", (current_duration_limit,current_duration_limit), " - ", round(1000000/current_duration_limit), " FPS")

kernel = cv.getStructuringElement(cv.MORPH_RECT, (3,3))

picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": current_conf,"format": "RGB888"})
picam2.configure(config)
picam2.set_controls({
    "FrameDurationLimits": (current_duration_limit,current_duration_limit)
})
picam2.start()
time.sleep(2)
phases = [
    "capture",
    "showImage",
    "blur",
    "cvtColor",
    "cvtSplit",
    "colorMask",
    "darkMask",
    "binary",
    "closure",
    "contour",
    ]

durations = {phase: [] for phase in phases}
if (not show_images): durations["showImage"].append(0)

start_time = time.perf_counter()
cpt = 0
capture_duration = 30
print ("Démarrage de la capture ",capture_duration,"s, press 'q' to stop")

while (time.perf_counter() < start_time + capture_duration) :
    t1 = time.perf_counter()
    image = picam2.capture_array()
    appendDuration("capture")
    cpt += 1
    if show_images:
        cv.imshow("Capture", image)
        key = cv.waitKey(1) & 0xFF
        if (key == ord("q")):
            break
        appendDuration("showImage")
    blur = cv.GaussianBlur(image, (5,5),0)
    appendDuration("blur")

    hsv = cv.cvtColor(blur, cv.COLOR_BGR2HSV)
    appendDuration("cvtColor")
    h,s,v= cv.split(hsv)
    appendDuration("cvtSplit")
    
    ret_val,masque_couleur = cv.threshold(s,100,255,cv.THRESH_BINARY)
    appendDuration("colorMask")

    ret_val,masque_sombre = cv.threshold(v, 130, 255, cv.THRESH_BINARY_INV)
    appendDuration("darkMask")

    binary = cv.bitwise_or(masque_sombre, masque_couleur)
    appendDuration("binary")

    closed = cv.morphologyEx(binary, cv.MORPH_CLOSE, kernel)
    appendDuration("closure")

    contours, hierarchy = cv.findContours(closed, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    appendDuration("contour")

    

end_capture_time = time.perf_counter()

metadata = picam2.capture_metadata()

end_metadata_time = time.perf_counter()

print("Metadata : ",metadata)
print("Camera_configuration : ", picam2.camera_configuration())
print("Camera_controls : ", picam2.camera_controls["FrameDurationLimits"])

picam2.stop()
end_stop_time = time.perf_counter()

picam2.close()
end_close_time = time.perf_counter()

duree_capture = end_capture_time - start_time
duree_metadata = end_metadata_time - end_capture_time
duree_stop = end_stop_time - end_capture_time
duree_close = end_close_time - end_stop_time

print(f"Durée de la capture : {duree_capture:.3f} s")
print(f"Durée de la rcupération des metadata : {duree_metadata:.3f} s")
print(f"Durée du picam2.stop() : {duree_stop:.3f} s")
print(f"Durée du picam2.close() : {duree_close:.3f} s")
print("Nbre d'images capturées : ", cpt)
if (duree_capture > 0):
    freq = cpt / duree_capture
    print(f"Fréquence : {freq:.2f} HZ")


cv.destroyAllWindows()
print("\n=================================\n")
print("Calcul des moyennes...")
print("|  Phase           |  Min        |  Mean       |  Med        |  Max        |  Dev        |  P95        |  P99        |  Argmax")
for phase in phases:
    print(f"|{phase:12s} : \
    {min(durations[phase]) * 1000:06.3f} ms \
    {fmean(durations[phase]) * 1000:06.3f} ms \
    {median(durations[phase]) * 1000:06.3f} ms \
    {max(durations[phase]) * 1000:06.3f} ms \
    {pstdev(durations[phase]) * 1000:06.3f} ms \
    {np.percentile(durations[phase],95) * 1000:06.3f} ms \
    {np.percentile(durations[phase],99) * 1000:06.3f} ms \
    {np.argmax(durations[phase])} \
    ")


