from PIL import Image 
import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import io, measure

img = io.imread('TestImageNEA.jpg')
plt.imshow(img)

#img = Image.open(r"C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\CodeTest1\TestImageNEA.jpg")
#img.show() # Shows the image in a new window
#img_array = np.array(img)
#print("Image array shape:", img_array.shape)
#cv2.imread(img, cv2.IMREAD_COLOR)

hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV) #convert to hsv
#cv2.imwrite(img, hsv)
mask = cv2.inRange(hsv, (0, 200, 20), (10, 255, 255))
result = cv2.bitwise_and(img, img, mask=mask)


cv2.imshow("Image", result)
cv2.waitKey()
#plt.imshow(mask)

# Find contours in the mask
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Draw lines between the centroids of the detected contours (colored dots)
for contour in contours:
    # Calculate the centroid of each contour
    M = cv2.moments(contour)
    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])

        # Draw a circle at the centroid
        cv2.circle(img, (cx, cy), 5, (0, 255, 0), -1)

# Draw lines between the centroids
for i in range(len(contours) - 1):
    x1, y1 = tuple(contours[i][0][0])
    x2, y2 = tuple(contours[i + 1][0][0])
    cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)

# Display the result
cv2.imshow("Result", img)
cv2.waitKey(0)
#cv2.destroyAllWindows()