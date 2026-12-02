import cv2
img = cv2.imread("input.jpg")
if img is None:
 raise SystemExit("Cannot open input.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, binary = cv2.threshold(gray, 0, 255,
 cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
n, labels, stats, centers = cv2.connectedComponentsWithStats(
 binary, connectivity=8)
for (x, y, w, h, area) in stats[1:]:
 cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
print("Objects detected:", n-1)
 
cv2.imwrite("binary.jpg", binary)
cv2.imwrite("object_output.jpg", img)
cv2.imshow("Binary Image", binary)
cv2.imshow("Object Counting", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
