<div align="center">

# 青鸾 · 企业微信 API · Python SDK

**把企业微信能力封装成稳定的 REST API：消息、客户、群聊、朋友圈、标签、文件、Webhook 回调。**

🎁 **注册即送「永久免费」1 个账号** · 免扫码沙箱试调 · 任意语言可调

[官网](https://www.qingluanbot.com) · [在线文档](https://api.qingluanbot.com/reference) · [免费开始](https://open.qingluanbot.com) · [场景方案](https://www.qingluanbot.com/scene/)

<br>

<img src="assets/contact-qr.png" width="170" alt="青鸾客服微信二维码">

📱 扫码添加客服微信 `qingluan_0654`，咨询接入

</div>

---

## 这是什么

直接对接企业微信底层，要自己扛登录保活、协议变动、掉线重连、风控——成本高又不稳。青鸾把这些挡在内部，对外只暴露**干净的 HTTP/JSON 接口**和**签名回调**。你只写几个调用，就能把企业微信接进自己的 CRM / ERP / 业务系统。

- 🎁 **永久免费 1 个账号**：注册就送，不限时间，够长期跑通与小规模使用
- 🏢 **企业用户**：申请 POC 可升级到 **5 个账号 / 30 天**，正式接入更多账号联系商务
- ✅ **语义化接口**：`POST /wecom/{资源}/{动作}`，统一信封，`code=0` 即成功
- ✅ **免扫码沙箱**：注册后无需扫码即可发一次真实调用、看完整入参出参
- ✅ **实时回调**：新消息 / 好友申请 / 群变更等事件签名转发到你的服务器
- ✅ **94 个接口全覆盖**，本 SDK 一一对应；多语言皆可调（Java / Go / Node / PHP / C#）

## 安装

```bash
git clone <本仓库地址> && cd qingluan-wecom-api
pip install -e .          # 安装 SDK（依赖 httpx）
```

## 快速开始

```python
from qingluan import QingluanClient

cli = QingluanClient("https://api.qingluanbot.com", "你的_API_Key")

# 发送文本消息
r = cli.messages_send_text(
    instance_guid="inst_xxxxxxxxxxxxxxxx",   # 扫码上号后获得
    content="你好 👋 来自青鸾 API",
    toId="对方ID",
    isNoNeedRead=False,
)
print(r["ok"], r["data"])
```

三步上手：① 到 [open.qingluanbot.com](https://open.qingluanbot.com) 注册（送永久免费 1 账号 + 自动生成 API Key）→ ② 「实例与回调」一键扫码上号拿 `instance_guid` → ③ 调接口。

不想写代码先试？用 `curl`：

```bash
curl -X POST https://api.qingluanbot.com/wecom/messages/send-text \
  -H "X-Qingluan-Key: 你的_API_Key" -H "Content-Type: application/json" \
  -d '{"instance_guid":"inst_xxxx","toId":"对方ID","content":"你好","isNoNeedRead":false}'
```

## 示例

- [`examples/send_message.py`](examples/send_message.py) —— 发送文本消息
- [`examples/webhook_receiver.py`](examples/webhook_receiver.py) —— 接收并验签回调事件（Flask）

## Webhook 回调验签

回调请求头带 `X-Qingluan-Signature` 与 `X-Qingluan-Timestamp`。验签：

```
HMAC-SHA256(回调密钥, 时间戳 + "." + 原始请求体)  → 十六进制，与 X-Qingluan-Signature 比对
```

> 调试可用[在线签名校验工具](https://www.qingluanbot.com/tools/webhook-signature.html)；不想自建服务器，控制台「回调信息预览」也能直接看收到的事件。

## 资源

- 📖 在线接口文档：https://api.qingluanbot.com/reference
- 🧭 场景方案（外部群 / 二次开发 / SCRM / 私域）：https://www.qingluanbot.com/scene/
- 🚀 免费注册（送永久免费 1 账号）：https://open.qingluanbot.com

## License

[MIT](LICENSE)
