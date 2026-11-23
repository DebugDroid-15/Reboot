import sys
from ultralytics import YOLO

model = YOLO("c:/PROJECTS/reboot/backend/yolov8n.pt")
print(model.names)
