from ultralytics import YOLO

# 导入基础模型作为预训练模型
model = YOLO("yolo11n.pt")

model.train(
    data = 'bvn.yaml',
    epochs = 50,
    worker = 0
)







# model = YOLO("runs/detect/train9/weights/best.pt")

# model(
#     source="D:/Tencent/环境搭建/环境搭建/ultralytics-8.3.86/datasets/BVN.mp4", 
#     show=True,
#     save=True)
# model.train(data="D:/Tencent/环境搭建/环境搭建/ultralytics-8.3.86/datasets/BVN.yaml", epochs=100)