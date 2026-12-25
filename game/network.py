import json
import socket
import threading

PORT = 55555


def get_local_ip():
  """自分のPCのWi-Fi上でのIPアドレスを取得する"""
  s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
  try:
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
  except Exception:
    ip = "127.0.0.1"
  finally:
    s.close()
  return ip


class P2PNetwork:

  def __init__(self):
    self.sock = None
    self.conn = None
    self.connected = False
    self.opponent_score = 0
    self.is_host = False
    self.status_msg = "Not Connected"

  def start_host(self):
    """ホスト（親）として待機を開始"""
    self.is_host = True
    self.status_msg = "Waiting for opponent..."
    threading.Thread(target=self._host_thread, daemon=True).start()

  def _host_thread(self):
    try:
      self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      self.sock.bind(("0.0.0.0", PORT))
      self.sock.listen(1)
      self.conn, addr = self.sock.accept()
      self.connected = True
      self.status_msg = "Connected!"
      self._receive_loop()
    except Exception as e:
      self.status_msg = f"Error: {e}"

  def join_game(self, host_ip):
    """ゲスト（子）としてホストに接続"""
    self.is_host = False
    self.status_msg = "Connecting..."
    threading.Thread(
        target=self._client_thread, args=(host_ip,), daemon=True
    ).start()

  def _client_thread(self, host_ip):
    try:
      self.conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      self.conn.connect((host_ip, PORT))
      self.connected = True
      self.status_msg = "Connected!"
      self._receive_loop()
    except Exception:
      self.status_msg = "Connection failed"

  def send_score(self, score):
    """自分のスコアを相手に送信"""
    if self.connected and self.conn:
      try:
        data = json.dumps({"score": score}) + "\n"
        self.conn.sendall(data.encode("utf-8"))
      except Exception:
        self.connected = False

  def _receive_loop(self):
    """相手からのスコアを常に受信し続ける"""
    buffer = ""
    while self.connected and self.conn:
      try:
        chunk = self.conn.recv(1024).decode("utf-8")
        if not chunk:
          break
        buffer += chunk
        while "\n" in buffer:
          line, buffer = buffer.split("\n", 1)
          msg = json.loads(line)
          if "score" in msg:
            self.opponent_score = msg["score"]
      except Exception:
        break
    self.connected = False
    self.status_msg = "Disconnected"

  def close(self):
    self.connected = False
    if self.conn:
      self.conn.close()
    if self.sock:
      self.sock.close()
