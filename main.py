import cv2

img = cv2.imread('shutterstock_253413775.jpg')
img1 = cv2.imread('shutterstock_253413775.jpg')
img2 = cv2.imread('shutterstock_253413775.jpg')
img3 = cv2.imread('shutterstock_253413775.jpg')

img1 = cv2.blur(img1,(8,8))
img2 = cv2.blur(img2,(17,17))
img3 = cv2.blur(img3,(35,35))
current_view = img
while True:
    cv2.imshow(" my app",current_view)
    key = cv2.waitKey(0)
    if key == ord('1'):
        current_view = img1
    if key == ord('2'):
        current_view = img2
    if key == ord('3'):
        current_view = img3
    if key == ord('q'):
        break
cv2.destroyAllWindows()
