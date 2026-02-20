# 1.导入yolo模块
from ultralytics import YOLO

# 2.创建模型
model = YOLO("yolo11n.pt")

# 3.训练模型
model(source="ultralytics/assets/bus.jpg")
