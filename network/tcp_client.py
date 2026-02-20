# =============================================================================
# network/tcp_client.py - TCP 客户端封装模块
# 封装 QTcpSocket 的连接、断开、发送和接收逻辑，与界面解耦
# =============================================================================

import json
from PySide6.QtCore import QObject, Signal
from PySide6.QtNetwork import QTcpSocket


class TcpClient(QObject):
    """
    TCP 客户端封装类（基于 PySide6 QTcpSocket）。

    Signals:
        connected: 成功连接到服务器时发射。
        disconnected: 与服务器断开连接时发射。
        data_received (str): 收到服务器消息时发射，携带消息内容。
        error_occurred (str): 发生错误时发射，携带错误描述。
    """

    connected = Signal()
    disconnected = Signal()
    data_received = Signal(str)
    error_occurred = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._socket = QTcpSocket(self)
        self._socket.connected.connect(self.connected)
        self._socket.disconnected.connect(self.disconnected)
        self._socket.readyRead.connect(self._on_ready_read)
        self._socket.errorOccurred.connect(self._on_error)

    # ------------------------------------------------------------------
    # 公开接口
    # ------------------------------------------------------------------

    def connect_to_server(self, host: str, port: int):
        """
        连接到指定的 TCP 服务端。

        Args:
            host (str): 服务器 IP 地址或主机名。
            port (int): 服务器端口号。
        """
        if self._socket.state() == QTcpSocket.SocketState.ConnectedState:
            self._socket.disconnectFromHost()
            return
        self._socket.connectToHost(host, port)

    def disconnect_from_server(self):
        """主动断开与服务器的连接。"""
        self._socket.disconnectFromHost()

    def is_connected(self) -> bool:
        """
        返回当前是否已连接到服务器。

        Returns:
            bool: True 表示已连接，False 表示未连接。
        """
        return self._socket.state() == QTcpSocket.SocketState.ConnectedState

    def send_dict(self, data: dict) -> int:
        """
        将字典序列化为 JSON 并通过 TCP 发送。
        每条消息以换行符 '\\n' 作为结束标志，供服务端按行分包读取。

        Args:
            data (dict): 待发送的 Python 字典。

        Returns:
            int: 成功写入缓冲区的字节数，未连接时返回 -1。
        """
        if not self.is_connected():
            return -1
        payload = (json.dumps(data, ensure_ascii=False) + "\n").encode("utf-8")
        self._socket.write(payload)
        return self._socket.bytesToWrite()

    # ------------------------------------------------------------------
    # 私有槽函数
    # ------------------------------------------------------------------

    def _on_ready_read(self):
        """接收服务器数据的槽函数（按行读取，支持粘包场景）。"""
        while self._socket.canReadLine():
            raw = self._socket.readLine()
            message = raw.data().decode("utf-8").strip()
            if message:
                self.data_received.emit(message)

    def _on_error(self, socket_error):
        """套接字错误处理槽函数。"""
        error_msg = self._socket.errorString()
        self.error_occurred.emit(f"网络错误: {error_msg}")
