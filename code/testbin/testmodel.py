from ultralytics import YOLO
import cv2 as cv 

MODEL_PATH = r"F:\workSpace\test2\code\JointSurvey\defect-yolo11x-10243\weights\best.pt"
IMG_PATH = r"F:\workSpace\test2\code\JointSurvey\data\images\train\23.png"


img = cv.imread(IMG_PATH)
model = YOLO(MODEL_PATH)

results = model(img)  


annotated_img = results[0].plot()  


cv.imshow("Detection Result", annotated_img)
cv.waitKey(0)
cv.destroyAllWindows()
 