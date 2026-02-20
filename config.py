# =============================================================================
# config.py - 项目全局配置文件
# 将所有硬编码常量集中到此文件，方便统一管理与维护
# =============================================================================

# --- 网络配置 ---
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8888

# --- 模型路径配置 ---
MODEL_BASE = "yolo11n.pt"                            # 基础 COCO 预训练模型
MODEL_ANIME = "runs/detect/train9/weights/best.pt"   # 自训练动漫模型
MODEL_OP = "OP.pt"                                   # OP 自训练模型

# 模型名称列表，与路径一一对应，用于下拉框显示
MODEL_NAMES = ["基础模型", "死神VS火影模型", "OP模型"]
MODEL_PATHS = [MODEL_BASE, MODEL_ANIME, MODEL_OP]

# --- 检测配置 ---
DEFAULT_CONF = 0.25           # 默认置信度阈值
CAMERA_TIMER_INTERVAL = 30    # 摄像头定时器间隔 (ms)
VIDEO_TIMER_INTERVAL = 30     # 视频定时器间隔 (ms)

# --- 支持的视频格式 ---
VIDEO_FILTER = "视频文件 (*.mp4 *.avi *.mov *.mkv *.flv *.wmv);;所有文件 (*)"

# --- 支持的图片格式 ---
IMAGE_DIR = "ultralytics/assets"
IMAGE_FILTER = "图片文件 (*.jpg *.png *.jpeg *.bmp);;所有文件 (*)"
