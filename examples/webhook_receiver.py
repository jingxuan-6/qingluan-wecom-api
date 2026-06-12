"""示例：接收并验签青鸾 Webhook 回调事件（Flask）。

青鸾把企业微信的新消息、好友申请、群变更等事件，实时签名转发到你登记的回调地址。
验签算法：HMAC-SHA256(回调密钥, 时间戳 + "." + 原始请求体) → 十六进制，与 X-Qingluan-Signature 比对。

运行：
1. pip install flask
2. 填入 CALLBACK_SECRET（控制台登记回调时获得）
3. python examples/webhook_receiver.py  → 把公网地址登记为回调地址
"""
import hashlib
import hmac
from flask import Flask, request, abort

CALLBACK_SECRET = "你的回调密钥"

app = Flask(__name__)


def verify_signature(secret: str, timestamp: str, raw_body: bytes, signature: str) -> bool:
    msg = timestamp.encode() + b"." + raw_body            # 时间戳 + "." + 原始 body
    expected = hmac.new(secret.encode(), msg, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, (signature or "").lower())


@app.post("/qingluan/callback")
def callback():
    timestamp = request.headers.get("X-Qingluan-Timestamp", "")
    signature = request.headers.get("X-Qingluan-Signature", "")
    raw_body = request.get_data()                          # 必须用原始字节验签

    if not verify_signature(CALLBACK_SECRET, timestamp, raw_body, signature):
        abort(401)                                         # 验签失败，可能被伪造

    event = request.get_json(silent=True) or {}
    print("收到可信事件：", event)
    # TODO: 在这里处理你的业务（写库 / 自动回复 / 同步 CRM …）
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
