# =============================================================================
# server.py - TCP 服务端主窗口
# 监听客户端连接，接收并解析目标检测结果 JSON 数据包，在界面上展示
# =============================================================================

import sys
import json

from PySide6.QtWidgets import QMainWindow, QApplication, QMessageBox
from PySide6.QtNetwork import QTcpServer, QHostAddress
from server_ui_ui import Ui_MainWindow

import config


class MainWindow(QMainWindow, Ui_MainWindow):
    """TCP 服务端主窗口，负责监听客户端并解析检测结果。"""

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.server = QTcpServer()
        self.client_socket = None
        # 用于处理 TCP 粘包的缓冲区
        self._recv_buffer = ""

        self.pushButton_listen.clicked.connect(self._start_listening)
        self.pushButton_clear.clicked.connect(self.textEdit.clear)
        self.pushButton_disconnect.clicked.connect(self._disconnect_client)

    # ==========================================================================
    # 服务器监听管理
    # ==========================================================================

    def _start_listening(self):
        """启动服务端监听，已监听时弹出提示。"""
        if self.server.isListening():
            QMessageBox.warning(self, "警告", "已在监听中，请勿重复操作。")
            self.textEdit.setText("已在监听中，请勿重复操作。")
            return

        if self.server.listen(QHostAddress.Any, config.SERVER_PORT):
            self.server.newConnection.connect(self._on_new_connection)
            self.textEdit.setText(f"开始监听端口 {config.SERVER_PORT}，等待客户端连接...")
        else:
            self.textEdit.setText("监听启动失败，请检查端口是否被占用。")

    # ==========================================================================
    # 客户端连接管理
    # ==========================================================================

    def _on_new_connection(self):
        """有新客户端连接时的处理函数。"""
        self.client_socket = self.server.nextPendingConnection()
        self.client_socket.readyRead.connect(self._on_data_received)
        self.client_socket.disconnected.connect(self._on_client_disconnected)
        self._recv_buffer = ""

        self.textEdit.append("✅ 客户端已连接")
        QMessageBox.information(self, "提示", "客户端已连接")

    def _disconnect_client(self):
        """主动断开当前客户端连接。"""
        if not self.client_socket:
            QMessageBox.warning(self, "警告", "尚未建立客户端连接。")
            self.textEdit.append("⚠️  尚未建立客户端连接")
            return

        if self.client_socket.state() == self.client_socket.SocketState.ConnectedState:
            self.client_socket.disconnectFromHost()
            self.textEdit.append("🔌 已主动断开客户端连接")
            QMessageBox.information(self, "提示", "已断开客户端连接")
        else:
            QMessageBox.warning(self, "警告", "当前没有活跃的客户端连接。")
            self.textEdit.append("⚠️  当前没有活跃的客户端连接")

    def _on_client_disconnected(self):
        """客户端主动断开时的处理函数。"""
        self.textEdit.append("🔌 客户端已断开连接")
        QMessageBox.information(self, "提示", "客户端已断开连接")
        self.client_socket = None
        self._recv_buffer = ""

    # ==========================================================================
    # 数据接收与解析（含粘包处理）
    # ==========================================================================

    def _on_data_received(self):
        """
        接收客户端数据。
        
        使用缓冲区按行（\\n）分割数据包，避免 TCP 粘包/拆包导致 JSON 解析失败。
        """
        raw = self.client_socket.readAll()
        self._recv_buffer += raw.data().decode("utf-8")

        # 按换行符分割，只处理完整的行
        while "\n" in self._recv_buffer:
            line, self._recv_buffer = self._recv_buffer.split("\n", 1)
            line = line.strip()
            if line:
                self._parse_and_display(line)

    def _parse_and_display(self, raw_json: str):
        """
        解析 JSON 字符串并将检测结果打印到界面。

        Args:
            raw_json (str): 从客户端接收的原始 JSON 字符串。
        """
        try:
            data = json.loads(raw_json)
        except json.JSONDecodeError as e:
            self.textEdit.append(f"❌ JSON 解析错误: {e}\n原始数据: {raw_json[:80]}")
            return

        object_list = data.get("object", [])
        boxes_list = data.get("boxes", [])
        boxes_num = data.get("boxes_num", 0)

        self.textEdit.append("─" * 40)
        self.textEdit.append(f"📦 收到检测包，共 {len(object_list)} 类，{boxes_num} 个目标：")

        for obj in object_list:
            class_id = obj["class_id"]
            class_name = obj["class_name"]
            class_num = obj["class_num"]
            self.textEdit.append(
                f"  • 类别 [{class_id}] {class_name}：共 {class_num} 个"
            )

            # 打印该类别对应的所有锚框
            for box in boxes_list:
                if box["class_id"] == class_id:
                    self.textEdit.append(
                        f"    └─ x:{box['x']:.4f}  y:{box['y']:.4f}  "
                        f"w:{box['w']:.4f}  h:{box['h']:.4f}"
                    )

        # 滚动到底部
        self.textEdit.verticalScrollBar().setValue(
            self.textEdit.verticalScrollBar().maximum()
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ui = MainWindow()
    ui.show()
    app.exec()