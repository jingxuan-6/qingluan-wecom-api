"""示例：发送一条企业微信文本消息。

运行前：
1. 到 https://open.qingluanbot.com 注册（注册即送永久免费 1 个账号 + 自动生成 API Key）
2. 「实例与回调」一键扫码上号，拿到 instance_guid（形如 inst_xxxx）
3. 填入下面的 API_KEY / INSTANCE_GUID / TO_ID，运行：python examples/send_message.py
"""
from qingluan import QingluanClient, QingluanError

API_KEY = "你的_API_Key"
INSTANCE_GUID = "inst_xxxxxxxxxxxxxxxx"
TO_ID = "对方ID"

cli = QingluanClient("https://api.qingluanbot.com", API_KEY)

try:
    r = cli.messages_send_text(
        instance_guid=INSTANCE_GUID,
        content="你好 👋 这是一条来自青鸾 API 的消息",
        toId=TO_ID,
        isNoNeedRead=False,
    )
    print("发送结果：", r.get("ok"), r.get("data"))
except QingluanError as e:
    print("发送失败：", e)
