# =============================================================================
# ui.py - 客户端主窗口
# 负责界面初始化、用户交互和页面切换逻辑
# 推理功能委托给 core.Detector，网络功能委托给 network.TcpClient
# =============================================================================

import sys
import cv2

from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import Qt, QTimer

from main_window_ui import Ui_MainWindow
import config
from core.detector import Detector
from network.tcp_client import TcpClient


def convert_to_qt_image(img_arr) -> QImage:
    """
    将 OpenCV BGR 格式的 numpy 数组转换为 QImage。

    Args:
        img_arr (numpy.ndarray): BGR 格式图像数组，shape 为 (H, W, C)。

    Returns:
        QImage: 转换后的 Qt 图像对象。
    """
    h, w, c = img_arr.shape
    return QImage(img_arr, w, h, w * c, QImage.Format.Format_BGR888)


class MainWindow(QMainWindow, Ui_MainWindow):
    """
    客户端主窗口。
    管理图像/摄像头/视频检测页面，以及 TCP 服务器连接页面。
    """

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # --- 核心组件初始化 ---
        self.detector = Detector(config.MODEL_BASE, conf=config.DEFAULT_CONF)
        self.tcp_client = TcpClient(parent=self)

        # --- UI 各模块初始化 ---
        self._init_page_selector()
        self._init_model_selector()
        self._init_camera()
        self._init_video()
        self._init_conf_slider()
        self._init_tcp_ui()

    # ==========================================================================
    # 页面切换
    # ==========================================================================

    def _init_page_selector(self):
        """初始化页面下拉切换框。"""
        self.ui.comboBox_page.addItems(["图像检测", "摄像头检测", "视频检测", "连接服务器"])
        self.ui.stackedWidget.setCurrentIndex(0)
        self.ui.comboBox_page.currentIndexChanged.connect(self._on_page_changed)
        self.ui.pushButton_image.clicked.connect(self._get_image_path)

    def _on_page_changed(self):
        """页面切换时停止当前页面正在进行的任务。"""
        index = self.ui.comboBox_page.currentIndex()
        self.ui.stackedWidget.setCurrentIndex(index)

        if index != 2:
            self.video_timer.stop()
        if index != 1:
            self.cap_timer.stop()
            self.cap.release()
            self.ui.label_orig_cap.clear()
            self.ui.label_det_cap.clear()
        if index == 0:
            self.ui.label_orig_img.clear()
            self.ui.label_det_img.clear()

    # ==========================================================================
    # 模型切换
    # ==========================================================================

    def _init_model_selector(self):
        """初始化模型选择下拉框。"""
        self.ui.comboBox_model.addItems(config.MODEL_NAMES)
        self.ui.comboBox_model.currentIndexChanged.connect(self._on_model_changed)

    def _on_model_changed(self, index: int):
        """根据下拉框选择动态切换 YOLO 模型。"""
        if 0 <= index < len(config.MODEL_PATHS):
            self.detector.load_model(config.MODEL_PATHS[index])
        else:
            print("未知模型索引，请检查 config.py > MODEL_PATHS 配置。")

    # ==========================================================================
    # 摄像头检测
    # ==========================================================================

    def _init_camera(self):
        """初始化摄像头相关控件与定时器。"""
        self.cap = cv2.VideoCapture()
        self.cap_timer = QTimer()
        self.cap_timer.setInterval(config.CAMERA_TIMER_INTERVAL)
        self.cap_timer.timeout.connect(self._cap_frame_process)
        self.ui.pushButton_cap.clicked.connect(self._toggle_camera)

    def _toggle_camera(self):
        """打开或关闭摄像头。"""
        if not self.cap.isOpened():
            if self.cap.open(0, cv2.CAP_DSHOW):
                print("摄像头已打开")
                self.ui.pushButton_cap.setText("关闭摄像头")
                self.cap_timer.start()
            else:
                QMessageBox.warning(self, "警告", "摄像头打开失败，请检查设备连接。")
        else:
            self.cap_timer.stop()
            self.cap.release()
            self.ui.pushButton_cap.setText("打开摄像头")
            self.ui.label_orig_cap.clear()
            self.ui.label_det_cap.clear()
            print("摄像头已关闭")

    def _cap_frame_process(self):
        """摄像头帧处理：读取一帧并执行目标检测。"""
        ret, frame = self.cap.read()
        if ret:
            self._run_detection(frame, self.ui.label_orig_cap, self.ui.label_det_cap)

    # ==========================================================================
    # 视频检测
    # ==========================================================================

    def _init_video(self):
        """初始化视频相关控件与定时器。"""
        self.video_cap = cv2.VideoCapture()
        self.video_paused = False
        self.progress_dragging = False

        self.video_timer = QTimer()
        self.video_timer.setInterval(config.VIDEO_TIMER_INTERVAL)
        self.video_timer.timeout.connect(self._video_frame_process)

        self.ui.pushButton_video.clicked.connect(self._toggle_video)
        self.ui.pushButton_pause.clicked.connect(self._toggle_video_pause)
        self.ui.horizontalSlider_progress.sliderPressed.connect(
            lambda: setattr(self, "progress_dragging", True)
        )
        self.ui.horizontalSlider_progress.sliderReleased.connect(self._on_slider_released)
        self.ui.horizontalSlider_progress.sliderMoved.connect(self._on_slider_moved)

    def _toggle_video(self):
        """打开或关闭视频文件。"""
        if not self.video_cap.isOpened():
            video_path, _ = QFileDialog.getOpenFileName(
                self, "选择视频文件", "", config.VIDEO_FILTER
            )
            if not video_path:
                print("未选择视频文件")
                return
            if self.video_cap.open(video_path):
                self.ui.pushButton_video.setText("关闭视频")
                self.ui.pushButton_pause.setText("暂停")
                self.video_paused = False
                self.ui.horizontalSlider_progress.setValue(0)
                self.video_timer.start()
                print("视频已打开")
            else:
                QMessageBox.warning(self, "警告", "视频文件打开失败，请检查文件格式。")
        else:
            self.video_timer.stop()
            self.video_cap.release()
            self.ui.pushButton_video.setText("选择视频")
            self.ui.pushButton_pause.setText("暂停")
            self.video_paused = False
            self.ui.horizontalSlider_progress.setValue(0)
            self.ui.label_orig_video.clear()
            self.ui.label_det_video.clear()
            print("视频已关闭")

    def _toggle_video_pause(self):
        """暂停或继续视频播放。"""
        if not self.video_cap.isOpened():
            return
        if self.video_paused:
            self.video_timer.start()
            self.video_paused = False
            self.ui.pushButton_pause.setText("暂停")
        else:
            self.video_timer.stop()
            self.video_paused = True
            self.ui.pushButton_pause.setText("继续")

    def _on_slider_released(self):
        """进度条释放后跳转到对应视频帧。"""
        if self.video_cap.isOpened():
            total = self.video_cap.get(cv2.CAP_PROP_FRAME_COUNT)
            target = int((self.ui.horizontalSlider_progress.value() / 100.0) * total)
            self.video_cap.set(cv2.CAP_PROP_POS_FRAMES, target)
        self.progress_dragging = False

    def _on_slider_moved(self, value: int):
        """拖动进度条时实时预览对应帧。"""
        if self.video_cap.isOpened() and self.progress_dragging:
            total = self.video_cap.get(cv2.CAP_PROP_FRAME_COUNT)
            target = int((value / 100.0) * total)
            self.video_cap.set(cv2.CAP_PROP_POS_FRAMES, target)
            ret, frame = self.video_cap.read()
            if ret:
                self._run_detection(frame, self.ui.label_orig_video, self.ui.label_det_video)

    def _update_progress_slider(self):
        """更新进度条同步当前播放位置。"""
        if self.video_cap.isOpened() and not self.progress_dragging:
            total = self.video_cap.get(cv2.CAP_PROP_FRAME_COUNT)
            if total > 0:
                current = self.video_cap.get(cv2.CAP_PROP_POS_FRAMES)
                self.ui.horizontalSlider_progress.setValue(int(current / total * 100))

    def _video_frame_process(self):
        """视频帧处理：读取一帧并执行目标检测，同步进度条。"""
        ret, frame = self.video_cap.read()
        if ret:
            self._run_detection(frame, self.ui.label_orig_video, self.ui.label_det_video)
            self._update_progress_slider()
        else:
            self.video_timer.stop()
            self.ui.label_orig_video.clear()
            self.ui.label_det_video.clear()
            self.ui.horizontalSlider_progress.setValue(0)
            print("视频播放结束")

    # ==========================================================================
    # 图像检测
    # ==========================================================================

    def _get_image_path(self):
        """弹出文件选择框获取图片路径后执行检测。"""
        path, _ = QFileDialog.getOpenFileName(
            self, "选择图片", config.IMAGE_DIR, config.IMAGE_FILTER
        )
        if path:
            self._run_detection(path, self.ui.label_orig_img, self.ui.label_det_img)
        else:
            print("未选择图片")

    # ==========================================================================
    # 置信度滑动条
    # ==========================================================================

    def _init_conf_slider(self):
        """初始化置信度滑动条并绑定事件。"""
        self.ui.horizontalSlider.valueChanged.connect(self._on_conf_changed)
        self.ui.label_conf_value.setText(f"置信度阈值：{config.DEFAULT_CONF:.2f}")

    def _on_conf_changed(self, value: int):
        """滑动条值变更时更新检测器的置信度阈值。"""
        conf = value / 100.0
        self.detector.set_conf(conf)
        self.ui.label_conf_value.setText(f"置信度阈值：{conf:.2f}")

    # ==========================================================================
    # 目标检测核心流程
    # ==========================================================================

    def _run_detection(self, source, orig_label, det_label):
        """
        执行目标检测完整流程：推理 → 显示 → 打包 → 发送。

        Args:
            source: 检测源（图片路径或 numpy 数组）。
            orig_label: 显示原始图像的 QLabel 控件。
            det_label: 显示检测结果图像的 QLabel 控件。
        """
        results = self.detector.predict(source)

        # 显示原始图像和检测结果图像
        self._show_image(results[0].orig_img, orig_label)
        self._show_image(results[0].plot(), det_label)

        # 打包结果并通过 TCP 发送
        detection_data = self.detector.package_results(results)
        bytes_sent = self.tcp_client.send_dict(detection_data)
        if bytes_sent > 0:
            print(f"已发送 {bytes_sent} 字节到服务器")

    def _show_image(self, img_arr, label):
        """
        将 numpy 图像数组缩放后显示在指定 QLabel 上。

        Args:
            img_arr (numpy.ndarray): BGR 格式图像数组。
            label (QLabel): 目标显示控件。
        """
        q_image = convert_to_qt_image(img_arr)
        pixmap = QPixmap.fromImage(q_image).scaled(
            label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        label.setPixmap(pixmap)

    # ==========================================================================
    # TCP 连接页面
    # ==========================================================================

    def _init_tcp_ui(self):
        """初始化 TCP 客户端页面控件与信号连接。"""
        self.ui.lineEdit_ip.setText(config.SERVER_HOST)
        self.ui.lineEdit_port.setText(str(config.SERVER_PORT))
        self.ui.pushButton_link.clicked.connect(self._toggle_tcp_connection)

        # 连接 TcpClient 信号到界面更新槽
        self.tcp_client.connected.connect(self._on_tcp_connected)
        self.tcp_client.disconnected.connect(self._on_tcp_disconnected)
        self.tcp_client.data_received.connect(self._on_server_data)
        self.tcp_client.error_occurred.connect(
            lambda msg: QMessageBox.warning(self, "网络错误", msg)
        )

    def _toggle_tcp_connection(self):
        """连接或断开 TCP 服务器。"""
        if self.tcp_client.is_connected():
            self.tcp_client.disconnect_from_server()
        else:
            host = self.ui.lineEdit_ip.text().strip()
            port_text = self.ui.lineEdit_port.text().strip()
            if not host or not port_text.isdigit():
                QMessageBox.warning(self, "参数错误", "请输入正确的 IP 地址和端口号。")
                return
            self.tcp_client.connect_to_server(host, int(port_text))
            print(f"正在连接服务器: {host}:{port_text}")

    def _on_tcp_connected(self):
        """TCP 成功连接后更新按钮样式。"""
        self.ui.pushButton_link.setStyleSheet("background-color: red;")
        self.ui.pushButton_link.setText("断开连接服务器")
        print("TCP 服务器连接成功")

    def _on_tcp_disconnected(self):
        """TCP 断开后恢复按钮样式。"""
        self.ui.pushButton_link.setStyleSheet("background-color: green;")
        self.ui.pushButton_link.setText("连接服务器")
        print("TCP 服务器已断开")

    def _on_server_data(self, message: str):
        """收到服务器消息时打印。"""
        print(f"[服务器消息] {message}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())