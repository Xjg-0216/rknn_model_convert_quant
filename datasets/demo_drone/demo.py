import cv2

img = cv2.imread("/home/xujg/code/rknn_model_zoo-v2.3.2/datasets/demo_drone/0bUJGgRWu9BI8dWGe9QA.jpg")
resized_img = cv2.resize(img, (1920, 1080))
cv2.imwrite("res.jpg", resized_img)
