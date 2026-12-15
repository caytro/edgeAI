#! /usr/bin/python3



from picamera2 import Picamera2
import cv2 as cv
import time
import numpy as np


#  useful resources

# picam2 = Picamera2()
# config = picam2.create_preview_configuration(main={"size": (640,480),"format": "RGB888"})
# picam2.configure(config)
# picam2.start()
# picam2.stop()
# image = picam2.capture_array()

my_confs = np.array([[640,480], [1280,720],[1920,1080],[2592,1944]])

nb_confs = my_confs.shape[0]

for i in range(nb_confs):
    print("\nConf ",i+1," : ", my_confs[i])
    picam2 = Picamera2()
    h_res = my_confs[i][0]
    v_res = my_confs[i][1]
    config = picam2.create_preview_configuration(main={"size": (h_res,v_res),"format": "RGB888"})
    picam2.configure(config)
    picam2.start()
    time.sleep(2)
    image = picam2.capture_array()


    shape = image.shape
    print("Spape : ",shape)

    nb = image.nbytes
    print("Size in memory :", nb)
    picam2.stop()
    picam2.close()

    result = cv.imwrite("TP1.3.1_" + str(i) + ".jpg" , image)

    if not result :
        print("Error while recording image")
    cv.imshow("First test", image)
    cv.waitKey(0)
    cv.destroyAllWindows()