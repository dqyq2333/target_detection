# =============================================================================
# core/detector.py - YOLO 目标检测核心模块
# 封装所有与模型推理相关的逻辑，与界面和网络完全解耦
# =============================================================================

import numpy as np
from ultralytics import YOLO


class Detector:
    """
    YOLO 目标检测器封装类。
    负责加载模型、执行推理，并将结果打包为标准格式。
    """

    def __init__(self, model_path: str, conf: float = 0.25):
        """
        初始化检测器。

        Args:
            model_path (str): YOLO 模型权重文件路径。
            conf (float): 检测置信度阈值，默认为 0.25。
        """
        self.conf = conf
        self.model = YOLO(model_path)

    def load_model(self, model_path: str):
        """
        动态更换/加载模型。

        Args:
            model_path (str): 新的 YOLO 模型权重文件路径。
        """
        self.model = YOLO(model_path)

    def set_conf(self, conf: float):
        """
        更新置信度阈值。

        Args:
            conf (float): 新的置信度阈值（0.0 ~ 1.0）。
        """
        self.conf = conf

    def predict(self, source) -> list:
        """
        对给定源进行目标检测推理。

        Args:
            source: 检测源，可以是文件路径(str)、numpy 图像数组等。

        Returns:
            list: ultralytics 原始 Results 列表。
        """
        return self.model(source=source, verbose=False, conf=self.conf)

    def package_results(self, results: list) -> dict:
        """
        将 YOLO 原始推理结果打包为标准 JSON 可序列化字典。

        打包格式:
        {
            "object": [{"class_id": int, "class_name": str, "class_num": int}, ...],
            "object_cls_num": int,
            "boxes": [{"class_id": int, "class_name": str, "x": float, "y": float,
                        "w": float, "h": float}, ...],
            "boxes_num": int
        }

        Args:
            results (list): YOLO predict() 返回的 Results 对象列表。

        Returns:
            dict: 标准化检测结果字典。
        """
        result = results[0]
        class_dict = result.names

        # 获取类别索引数组
        classes_tensor = result.boxes.cls.cpu()
        classes_labels_arr = classes_tensor.detach().numpy()

        # 统计各类别唯一值及数量
        class_arr, class_num_arr = np.unique(classes_labels_arr, return_counts=True)

        detection_data = {
            "object": [],
            "object_cls_num": len(class_arr),
            "boxes": [],
            "boxes_num": len(classes_labels_arr),
        }

        # 打包各类别信息
        for i, class_idx in enumerate(class_arr):
            index = int(class_idx)
            detection_data["object"].append({
                "class_id": index,
                "class_name": class_dict[index],
                "class_num": int(class_num_arr[i]),
            })

        # 打包各锚框信息（归一化坐标 xywhn）
        xywhn_arr = result.boxes.xywhn.cpu().detach().numpy()
        for i, box in enumerate(xywhn_arr):
            index = int(classes_labels_arr[i])
            x, y, w, h = box
            detection_data["boxes"].append({
                "class_id": index,
                "class_name": class_dict[index],
                "x": round(float(x), 4),
                "y": round(float(y), 4),
                "w": round(float(w), 4),
                "h": round(float(h), 4),
            })

        return detection_data
