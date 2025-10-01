Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import cv2
esp32_ip = "http://10.112.239.179/stream"
# Open video stream
cap = cv2.VideoCapture(esp32_ip)
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    cv2.imshow("ESP32-CAM Stream", frame)

    
# Press 'q' to quit if cv2.waitKey(1) & 0xFF == ord('q'): break
cap.release()
cv2.destroyAllWindows()

import cv2
import numpy as np
# Capture from ESP32-CAM
cap = cv2.VideoCapture("http://10.112.239.179/stream")
while True:
    ret, frame = cap.read()
    if not ret: break

    # Convert to grayscale (simplifies analysis) gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
... 
... # Apply Gaussian Blur (reduces noise) blurred = cv2.GaussianBlur(gray, (5,5), 0)
... 
... # Thresholding (binary image) _, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY)
... 
... cv2.imshow("Original", frame)
... cv2.imshow("Thresholded", thresh)
...  if cv2.waitKey(1) & 0xFF == ord('q'): break
... cap.release()
... cv2.destroyAllWindows()
... 
... import cv2
... import numpy as np
... cap = cv2.VideoCapture("http://10.112.239.179/stream")
... # Use background subtraction to detect moving sperm 
... fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=25, detectShadows=False)
... while True:
...     ret, frame = cap.read()
...     if not ret:
...         break
... 
...     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
... fgmask = fgbg.apply(gray)
...  # Find contours of moving sperm
...     contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
... 
...     for cnt in contours:
...         if cv2.contourArea(cnt) > 5:  # Filter tiny noise
...             x, y, w, h = cv2.boundingRect(cnt)
...             cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 1)
... cv2.imshow("Sperm Tracking", frame)
... if cv2.waitKey(1) & 0xFF == ord('q'):
...         Break
... cap.release()
... cv2.destroyAllWindows()
... 




















