"""青鸾 WeCom 开放平台 Python SDK（自动生成）。

用法:
    from qingluan import QingluanClient
    cli = QingluanClient("https://api.qingluanbot.com", "你的APIKey")
    r = cli.messages_send_text(instance_guid="inst_xxx", content="hi", toId="...", isNoNeedRead=False)
    print(r["ok"], r["data"])
"""
import httpx


class QingluanError(Exception):
    pass


class QingluanClient:
    """青鸾开放平台客户端。所有方法返回统一信封 dict: {ok, code, message, request_id, data}。"""

    def __init__(self, base_url, api_key, timeout=30):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def _headers(self):
        return {"X-Qingluan-Key": self.api_key, "Content-Type": "application/json"}

    def _call(self, endpoint, instance_guid, params):
        body = {k: v for k, v in (params or {}).items() if v is not None}
        if instance_guid is not None:
            body["instance_guid"] = instance_guid
        with httpx.Client(timeout=self.timeout) as c:
            resp = c.post(self.base_url + endpoint, headers=self._headers(), json=body)
        try:
            return resp.json()
        except Exception:
            raise QingluanError("响应解析失败: HTTP %s" % resp.status_code)

    def _upload(self, endpoint, instance_guid, file_path, fields=None):
        data = {k: str(v) for k, v in (fields or {}).items() if v is not None}
        if instance_guid is not None:
            data["instance_guid"] = instance_guid
        with open(file_path, "rb") as f:
            files = {"file": (file_path.split('/')[-1], f.read())}
        headers = {"X-Qingluan-Key": self.api_key}
        with httpx.Client(timeout=self.timeout) as c:
            resp = c.post(self.base_url + endpoint, headers=headers, data=data, files=files)
        try:
            return resp.json()
        except Exception:
            raise QingluanError("响应解析失败: HTTP %s" % resp.status_code)

    def catalog(self):
        """能力目录。"""
        with httpx.Client(timeout=self.timeout) as c:
            return c.get(self.base_url + "/wecom/catalog", headers=self._headers()).json()

    def instances_set_callback(self, instance_guid, callbackUrl=None):
        """配置回调地址（实例与登录·写操作）。

        参数:
            callbackUrl (必填)
        """
        return self._call("/wecom/instances/set-callback", instance_guid, {"callbackUrl": callbackUrl})

    def instances_create_client(self, instance_guid, areaCode=None, deviceName=None, deviceType=None, proxyUrl=None, clientVersion=None):
        """创建设备(步骤一)（实例与登录·写操作）。

        参数:
            areaCode (必填) - 地区id对照表 110000：北京市 | 120000：天津市 | 130000：河北省 | 140000：山西省 | 210000：辽宁省 | 220000：
            deviceName (必填) - XXX的XX设备
            deviceType (必填) - 非必须，0-ipad, 2-windows（默认为ipad,目前支持ipad,windows）
            proxyUrl (必填) - 格式必须为:socks5://user:pass@127.0.0.12:8080，目前只支持socks5。如无sk5代理请使用地区ID
            clientVersion (可选) - 设备版本号
        """
        return self._call("/wecom/instances/create-client", instance_guid, {"areaCode": areaCode, "deviceName": deviceName, "deviceType": deviceType, "proxyUrl": proxyUrl, "clientVersion": clientVersion})

    def auth_get_login_qrcode(self, instance_guid, useCache=None):
        """获取登录二维码(步骤二)（实例与登录·只读）。

        参数:
            useCache (必填) - 是否使用缓存数据
        """
        return self._call("/wecom/auth/get-login-qrcode", instance_guid, {"useCache": useCache})

    def auth_verify_login_qrcode(self, instance_guid, code=None):
        """校验登录验证码(步骤三)（实例与登录·写操作）。

        参数:
            code (必填) - 认证验证码
        """
        return self._call("/wecom/auth/verify-login-qrcode", instance_guid, {"code": code})

    def auth_check_login_qr_code(self, instance_guid):
        """查询扫码状态(步骤四)（实例与登录·只读）。

        """
        return self._call("/wecom/auth/check-login-qr-code", instance_guid, {})

    def auth_manual_login(self, instance_guid):
        """二次登录（实例与登录·写操作）。

        """
        return self._call("/wecom/auth/manual-login", instance_guid, {})

    def instances_restore_client(self, instance_guid):
        """恢复设备（实例与登录·写操作）。

        """
        return self._call("/wecom/instances/restore-client", instance_guid, {})

    def instances_stop_client(self, instance_guid):
        """停止设备（实例与登录·写操作）。

        """
        return self._call("/wecom/instances/stop-client", instance_guid, {})

    def auth_check_login(self, instance_guid):
        """查询在线状态（实例与登录·只读）。

        """
        return self._call("/wecom/auth/check-login", instance_guid, {})

    def account_logout(self, instance_guid):
        """退出设备（账号·写操作）。

        """
        return self._call("/wecom/account/logout", instance_guid, {})

    def contacts_get_wx_contact_list(self, instance_guid, bizType=None, currentSeq=None, limit=None):
        """外部联系人&申请列表（联系人·只读）。

        参数:
            bizType (必填) - 1、外部联系人列表 2、好友申请列表
            currentSeq (必填) - 默认为0，后续传接口返回的数据
            limit (必填) - 建议不超50
        """
        return self._call("/wecom/contacts/get-wx-contact-list", instance_guid, {"bizType": bizType, "currentSeq": currentSeq, "limit": limit})

    def contacts_get_wx_work_contact_list(self, instance_guid, clientVersion=None, limit=None):
        """内部联系人列表（联系人·只读）。

        参数:
            clientVersion (必填) - 首次传空，后续传接口返回的
            limit (必填) - 建议不超50
        """
        return self._call("/wecom/contacts/get-wx-work-contact-list", instance_guid, {"clientVersion": clientVersion, "limit": limit})

    def contacts_batch_get_userinfo(self, instance_guid, userIdList=None):
        """获取联系人基本信息（联系人·只读）。

        参数:
            userIdList (必填)
        """
        return self._call("/wecom/contacts/batch-get-userinfo", instance_guid, {"userIdList": userIdList})

    def contacts_search_contact(self, instance_guid, keyword=None):
        """搜索联系人（联系人·只读）。

        参数:
            keyword (必填) - 手机号
        """
        return self._call("/wecom/contacts/search-contact", instance_guid, {"keyword": keyword})

    def contacts_add_search_wx_contact(self, instance_guid, unionId=None, userId=None, verifyText=None):
        """添加个微联系人（联系人·只读）。

        参数:
            unionId (必填)
            userId (必填)
            verifyText (必填)
        """
        return self._call("/wecom/contacts/add-search-wx-contact", instance_guid, {"unionId": unionId, "userId": userId, "verifyText": verifyText})

    def contacts_add_search_wx_work_contact(self, instance_guid, corpId=None, ticket=None, userId=None, verifyText=None):
        """添加企微联系人（联系人·只读）。

        参数:
            corpId (必填)
            ticket (必填)
            userId (必填)
            verifyText (必填)
        """
        return self._call("/wecom/contacts/add-search-wx-work-contact", instance_guid, {"corpId": corpId, "ticket": ticket, "userId": userId, "verifyText": verifyText})

    def contacts_add_room_contact(self, instance_guid, roomId=None, userId=None, verifyText=None):
        """添加群成员好友（联系人·写操作）。

        参数:
            roomId (必填) - 群聊ID
            userId (必填) - 用户ID
            verifyText (必填) - 验证消息
        """
        return self._call("/wecom/contacts/add-room-contact", instance_guid, {"roomId": roomId, "userId": userId, "verifyText": verifyText})

    def contacts_add_card_contact(self, instance_guid, fromRoomId=None, presenterId=None, userId=None, verifyText=None):
        """添加企微名片（联系人·写操作）。

        参数:
            fromRoomId (必填)
            presenterId (必填) - 推荐者userid
            userId (必填)
            verifyText (必填)
        """
        return self._call("/wecom/contacts/add-card-contact", instance_guid, {"fromRoomId": fromRoomId, "presenterId": presenterId, "userId": userId, "verifyText": verifyText})

    def contacts_add_deleted_contact(self, instance_guid, userId=None, verifyText=None):
        """添加单删联系人（联系人·写操作）。

        参数:
            userId (必填) - 好友ID
            verifyText (必填) - 验证信息
        """
        return self._call("/wecom/contacts/add-deleted-contact", instance_guid, {"userId": userId, "verifyText": verifyText})

    def contacts_agree_contact(self, instance_guid, corpId=None, userId=None):
        """同意好友申请（联系人·写操作）。

        参数:
            corpId (必填) - 企业ID
            userId (必填) - 用户ID
        """
        return self._call("/wecom/contacts/agree-contact", instance_guid, {"corpId": corpId, "userId": userId})

    def contacts_update_wx_contact(self, instance_guid, desc=None, mobileList=None, remark=None, userId=None):
        """修改个微联系人信息（联系人·写操作）。

        参数:
            desc (必填) - 描述信息
            mobileList (必填) - 电话列表
            remark (必填) - 备注信息
            userId (必填) - 用户ID
        """
        return self._call("/wecom/contacts/update-wx-contact", instance_guid, {"desc": desc, "mobileList": mobileList, "remark": remark, "userId": userId})

    def contacts_update_wx_work_contact(self, instance_guid, desc=None, remark=None, userId=None):
        """修改企微联系人信息（联系人·写操作）。

        参数:
            desc (必填) - 描述信息
            remark (必填) - 备注信息
            userId (必填) - 用户ID
        """
        return self._call("/wecom/contacts/update-wx-work-contact", instance_guid, {"desc": desc, "remark": remark, "userId": userId})

    def contacts_delete_contact(self, instance_guid, userId=None):
        """删除联系人（联系人·写操作）。

        参数:
            userId (必填) - 用户ID
        """
        return self._call("/wecom/contacts/delete-contact", instance_guid, {"userId": userId})

    def contacts_openid(self, instance_guid, userIdList=None):
        """openid转userid（联系人·写操作）。

        参数:
            userIdList (必填)
        """
        return self._call("/wecom/contacts/openid", instance_guid, {"userIdList": userIdList})

    def files_cdn_wx_download(self, instance_guid, fileAeskey=None, fileId=None, fileMd5=None):
        """CDN文件转URL（文件·写操作）。

        参数:
            fileAeskey (必填) - 文件AES
            fileId (必填) - 文件ID
            fileMd5 (必填) - 文件MD5
        """
        return self._call("/wecom/files/cdn-wx-download", instance_guid, {"fileAeskey": fileAeskey, "fileId": fileId, "fileMd5": fileMd5})

    def files_cdn_big_upload(self, instance_guid, file_path, fileType=None):
        """上传文件（文件·文件上传）。"""
        return self._upload("/wecom/files/cdn-big-upload", instance_guid, file_path, {"fileType": fileType})

    def files_cdn_big_upload_by_url(self, instance_guid, fileType=None, fileUrl=None, filename=None):
        """通过URL上传文件（文件·写操作）。

        参数:
            fileType (必填) - 1: jpg图片, 4: mp4视频, 5: 文件(也包括语音amr文件)
            fileUrl (必填)
            filename (必填)
        """
        return self._call("/wecom/files/cdn-big-upload-by-url", instance_guid, {"fileType": fileType, "fileUrl": fileUrl, "filename": filename})

    def files_cdn_upload_by_url_async(self, instance_guid, fileType=None, fileUrl=None, filename=None):
        """异步上传文件（文件·写操作）。

        参数:
            fileType (必填) - 1: jpg图片, 4: mp4视频, 5: 文件(也包括语音silk文件)
            fileUrl (必填) - 文件url地址
            filename (必填) - 文件名称
        """
        return self._call("/wecom/files/cdn-upload-by-url-async", instance_guid, {"fileType": fileType, "fileUrl": fileUrl, "filename": filename})

    def files_cdn_big_file_upload_by_url_async(self, instance_guid, fileType=None, fileUrl=None, filename=None):
        """异步上传大文件（文件·写操作）。

        参数:
            fileType (必填) - 22大视频 35大文件
            fileUrl (必填) - 文件url地址
            filename (必填) - 文件名称
        """
        return self._call("/wecom/files/cdn-big-file-upload-by-url-async", instance_guid, {"fileType": fileType, "fileUrl": fileUrl, "filename": filename})

    def files_wx_download(self, instance_guid, fileAeskey=None, fileAuthkey=None, fileSize=None, fileType=None, fileUrl=None):
        """下载个微文件（文件·写操作）。

        参数:
            fileAeskey (必填) - AesKey
            fileAuthkey (必填) - AuthKey
            fileSize (必填) - 文件大小
            fileType (必填) - 1: 大图 2: 小图  3: 视频/图片缩略图  4: 视频  5: 文件/语音文件
            fileUrl (必填) - 文件链接
        """
        return self._call("/wecom/files/wx-download", instance_guid, {"fileAeskey": fileAeskey, "fileAuthkey": fileAuthkey, "fileSize": fileSize, "fileType": fileType, "fileUrl": fileUrl})

    def files_wx_work_download(self, instance_guid, fileAeskey=None, fileId=None, fileSize=None, fileType=None):
        """下载企微文件（文件·写操作）。

        参数:
            fileAeskey (必填)
            fileId (必填)
            fileSize (必填)
            fileType (必填) - 1: 大图  2: 小图  3: 视频/图片缩略图. 4: 视频. 5: 文件/语音文件
        """
        return self._call("/wecom/files/wx-work-download", instance_guid, {"fileAeskey": fileAeskey, "fileId": fileId, "fileSize": fileSize, "fileType": fileType})

    def files_wx_download_async(self, instance_guid, fileAeskey=None, fileAuthkey=None, fileSize=None, fileType=None, fileUrl=None):
        """异步下载个微文件（文件·写操作）。

        参数:
            fileAeskey (必填)
            fileAuthkey (必填)
            fileSize (必填) - 文件大小
            fileType (必填) - 1: 大图. 如果【接收图片消息】中的字段 image_has_hd=1,或者fileBigHttpUrl有值， 则可以使用这个type下载 2: 小图. 如果
            fileUrl (必填)
        """
        return self._call("/wecom/files/wx-download-async", instance_guid, {"fileAeskey": fileAeskey, "fileAuthkey": fileAuthkey, "fileSize": fileSize, "fileType": fileType, "fileUrl": fileUrl})

    def files_wx_work_download_async(self, instance_guid, fileAeskey=None, fileId=None, fileSize=None, fileType=None):
        """异步下载企微文件（文件·写操作）。

        参数:
            fileAeskey (必填)
            fileId (必填) - 文件ID
            fileSize (必填) - 文件大小
            fileType (必填) - 1: 大图. 如果【接收图片消息】中的字段 image_has_hd=1, 则可以使用这个type下载         2: 小图. 如果image_has_h
        """
        return self._call("/wecom/files/wx-work-download-async", instance_guid, {"fileAeskey": fileAeskey, "fileId": fileId, "fileSize": fileSize, "fileType": fileType})

    def messages_send_text(self, instance_guid, content=None, isNoNeedRead=None, toId=None):
        """发送文本消息（消息·写操作）。

        参数:
            content (必填) - 发送内容
            isNoNeedRead (必填) - 是否禁止回执，默认不禁止 false(true/false)
            toId (必填) - 接收人/群组ID
        """
        return self._call("/wecom/messages/send-text", instance_guid, {"content": content, "isNoNeedRead": isNoNeedRead, "toId": toId})

    def messages_send_hyper_text(self, instance_guid, content=None, toId=None):
        """发送富文本消息（消息·写操作）。

        参数:
            content (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-hyper-text", instance_guid, {"content": content, "toId": toId})

    def messages_send_image(self, instance_guid, fileAesKey=None, fileId=None, fileKey=None, fileMd5=None, fileSize=None, filename=None, toId=None):
        """发送图片（消息·写操作）。

        参数:
            fileAesKey (必填)
            fileId (必填)
            fileKey (必填)
            fileMd5 (必填)
            fileSize (必填)
            filename (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-image", instance_guid, {"fileAesKey": fileAesKey, "fileId": fileId, "fileKey": fileKey, "fileMd5": fileMd5, "fileSize": fileSize, "filename": filename, "toId": toId})

    def messages_insert_collection_msg(self, instance_guid, msgData=None, type=None):
        """收藏GIF表情（消息·写操作）。

        参数:
            msgData (必填)
            type (必填) - 默认29
        """
        return self._call("/wecom/messages/insert-collection-msg", instance_guid, {"msgData": msgData, "type": type})

    def messages_send_gif(self, instance_guid, toId=None, wxFileUrl=None):
        """发送GIF表情（消息·写操作）。

        参数:
            toId (必填)
            wxFileUrl (必填)
        """
        return self._call("/wecom/messages/send-gif", instance_guid, {"toId": toId, "wxFileUrl": wxFileUrl})

    def messages_send_video(self, instance_guid, coverImageSize=None, duration=None, fileAesKey=None, fileId=None, fileMd5=None, fileSize=None, filename=None, toId=None):
        """发送视频（消息·写操作）。

        参数:
            coverImageSize (必填)
            duration (必填)
            fileAesKey (必填)
            fileId (必填)
            fileMd5 (必填)
            fileSize (必填)
            filename (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-video", instance_guid, {"coverImageSize": coverImageSize, "duration": duration, "fileAesKey": fileAesKey, "fileId": fileId, "fileMd5": fileMd5, "fileSize": fileSize, "filename": filename, "toId": toId})

    def messages_send_file(self, instance_guid, fileAesKey=None, fileId=None, fileSize=None, filename=None, toId=None):
        """发送文件（消息·写操作）。

        参数:
            fileAesKey (必填)
            fileId (必填)
            fileSize (必填)
            filename (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-file", instance_guid, {"fileAesKey": fileAesKey, "fileId": fileId, "fileSize": fileSize, "filename": filename, "toId": toId})

    def messages_send_voice(self, instance_guid, fileAesKey=None, fileId=None, fileSize=None, toId=None, voiceTime=None):
        """发送语音（消息·写操作）。

        参数:
            fileAesKey (必填)
            fileId (必填)
            fileSize (必填)
            toId (必填)
            voiceTime (必填)
        """
        return self._call("/wecom/messages/send-voice", instance_guid, {"fileAesKey": fileAesKey, "fileId": fileId, "fileSize": fileSize, "toId": toId, "voiceTime": voiceTime})

    def messages_send_link(self, instance_guid, desc=None, iconUrl=None, linkUrl=None, title=None, toId=None):
        """发送链接（消息·写操作）。

        参数:
            desc (必填) - 描述
            iconUrl (必填)
            linkUrl (必填)
            title (必填) - 标题内容
            toId (必填) - 接收消息的用户或群组ID
        """
        return self._call("/wecom/messages/send-link", instance_guid, {"desc": desc, "iconUrl": iconUrl, "linkUrl": linkUrl, "title": title, "toId": toId})

    def messages_send_weapp(self, instance_guid, appId=None, coverFileAesKey=None, coverFileId=None, coverFileSize=None, desc=None, pagePath=None, thumbUrl=None, title=None, toId=None, username=None):
        """发送小程序（消息·写操作）。

        参数:
            appId (必填)
            coverFileAesKey (必填)
            coverFileId (必填)
            coverFileSize (必填)
            desc (必填)
            pagePath (必填)
            thumbUrl (必填)
            title (必填)
            toId (必填)
            username (必填)
        """
        return self._call("/wecom/messages/send-weapp", instance_guid, {"appId": appId, "coverFileAesKey": coverFileAesKey, "coverFileId": coverFileId, "coverFileSize": coverFileSize, "desc": desc, "pagePath": pagePath, "thumbUrl": thumbUrl, "title": title, "toId": toId, "username": username})

    def messages_send_personal_card(self, instance_guid, sharedId=None, toId=None):
        """发送名片（消息·写操作）。

        参数:
            sharedId (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-personal-card", instance_guid, {"sharedId": sharedId, "toId": toId})

    def messages_send_feed_video(self, instance_guid, channelName=None, channelUrl=None, coverUrl=None, encodeData=None, feedId=None, feedNo=None, headImgUrl=None, toId=None, username=None):
        """发送视频号（消息·写操作）。

        参数:
            channelName (必填)
            channelUrl (必填)
            coverUrl (必填)
            encodeData (必填)
            feedId (必填)
            feedNo (必填)
            headImgUrl (必填)
            toId (必填)
            username (必填)
        """
        return self._call("/wecom/messages/send-feed-video", instance_guid, {"channelName": channelName, "channelUrl": channelUrl, "coverUrl": coverUrl, "encodeData": encodeData, "feedId": feedId, "feedNo": feedNo, "headImgUrl": headImgUrl, "toId": toId, "username": username})

    def messages_send_location(self, instance_guid, address=None, latitude=None, longitude=None, title=None, toId=None):
        """发送位置（消息·写操作）。

        参数:
            address (必填)
            latitude (必填)
            longitude (必填)
            title (必填)
            toId (必填)
        """
        return self._call("/wecom/messages/send-location", instance_guid, {"address": address, "latitude": latitude, "longitude": longitude, "title": title, "toId": toId})

    def messages_revoke_msg(self, instance_guid, chatId=None, msgServerId=None):
        """撤回消息（消息·写操作）。

        参数:
            chatId (必填) - 会话id，=sessionId
            msgServerId (必填)
        """
        return self._call("/wecom/messages/revoke-msg", instance_guid, {"chatId": chatId, "msgServerId": msgServerId})

    def messages_status_modify(self, instance_guid, chatId=None, modifyType=None):
        """修改消息状态（消息·只读）。

        参数:
            chatId (必填) - 会话id，=sessionId
            modifyType (必填) - 1: 标记为已读             2: 标记为未读             3: 清空聊天记录             4: 从聊天列表删除该聊天
        """
        return self._call("/wecom/messages/status-modify", instance_guid, {"chatId": chatId, "modifyType": modifyType})

    def messages_room_top_message_list(self, instance_guid, roomId=None):
        """群消息置顶列表（消息·只读）。

        参数:
            roomId (必填)
        """
        return self._call("/wecom/messages/room-top-message-list", instance_guid, {"roomId": roomId})

    def messages_room_top_message_set(self, instance_guid, msgData=None, msgId=None, msgSenderId=None, msgTimestamp=None, msgType=None, roomId=None):
        """添加群消息置顶（消息·写操作）。

        参数:
            msgData (必填) - 消息内容，根据msgType不同，msgData也不同。数据格式详见各个消息的发送api
            msgId (必填) - 消息id
            msgSenderId (必填) - 消息发送人userId
            msgTimestamp (必填) - 消息发送时间戳
            msgType (必填) - 消息类型
            roomId (必填) - 群id
        """
        return self._call("/wecom/messages/room-top-message-set", instance_guid, {"msgData": msgData, "msgId": msgId, "msgSenderId": msgSenderId, "msgTimestamp": msgTimestamp, "msgType": msgType, "roomId": roomId})

    def messages_room_top_message_se(self, instance_guid, roomId=None, seq=None):
        """移除群消息置顶（消息·写操作）。

        参数:
            roomId (必填) - 群id
            seq (必填) - 置顶消息id
        """
        return self._call("/wecom/messages/room-top-message-se", instance_guid, {"roomId": roomId, "seq": seq})

    def messages_send_group_msg(self, instance_guid, msgList=None, sendType=None, toIdList=None):
        """发起群发消息（消息·写操作）。

        参数:
            msgList (必填)
            sendType (必填) - 0: 表示外部联系人 1: 表示外部群
            toIdList (必填)
        """
        return self._call("/wecom/messages/send-group-msg", instance_guid, {"msgList": msgList, "sendType": sendType, "toIdList": toIdList})

    def messages_send_group_msg_status(self, instance_guid, endDetailId=None, groupMsgId=None):
        """查询群发状态（消息·只读）。

        参数:
            endDetailId (必填) - 查询登录状态列表最大查询量
            groupMsgId (必填) - 群发消息id
        """
        return self._call("/wecom/messages/send-group-msg-status", instance_guid, {"endDetailId": endDetailId, "groupMsgId": groupMsgId})

    def messages_send_group_msg_rule(self, instance_guid):
        """查询群发规则（消息·写操作）。

        """
        return self._call("/wecom/messages/send-group-msg-rule", instance_guid, {})

    def messages_sync_msg(self, instance_guid, limit=None, msgSeq=None):
        """同步历史消息分页（消息·写操作）。

        参数:
            limit (必填)
            msgSeq (必填) - 分页使用，首次传0，下次传入返回值msgSeq
        """
        return self._call("/wecom/messages/sync-msg", instance_guid, {"limit": limit, "msgSeq": msgSeq})

    def sessions_get_session_page(self, instance_guid, currentSeq=None):
        """会话列表分页（会话·只读）。

        参数:
            currentSeq (必填)
        """
        return self._call("/wecom/sessions/get-session-page", instance_guid, {"currentSeq": currentSeq})

    def sessions_set_session_cmd(self, instance_guid, chatId=None, chatType=None):
        """编辑会话分组（会话·写操作）。

        参数:
            chatId (必填)
            chatType (必填) - 1: 置顶         2: 取消置顶         3: 开启免打扰         4: 取消免打扰         5: 保存群聊到通讯录     
        """
        return self._call("/wecom/sessions/set-session-cmd", instance_guid, {"chatId": chatId, "chatType": chatType})

    def sessions_get_session_list(self, instance_guid):
        """查询会话分组（会话·只读）。

        """
        return self._call("/wecom/sessions/get-session-list", instance_guid, {})

    def rooms_get_room_list(self, instance_guid, nextStartIndex=None):
        """群组列表分页（群聊·只读）。

        参数:
            nextStartIndex (必填) - 默认为0，后续传接口返回的
        """
        return self._call("/wecom/rooms/get-room-list", instance_guid, {"nextStartIndex": nextStartIndex})

    def rooms_batch_get_room_detail(self, instance_guid, roomIdList=None):
        """获取群详情（群聊·只读）。

        参数:
            roomIdList (必填) - 群组信息
        """
        return self._call("/wecom/rooms/batch-get-room-detail", instance_guid, {"roomIdList": roomIdList})

    def rooms_create_room(self, instance_guid, isOuterRoom=None, memberList=None):
        """创建外部群组（群聊·写操作）。

        参数:
            isOuterRoom (必填)
            memberList (必填) - 拉取群成员
        """
        return self._call("/wecom/rooms/create-room", instance_guid, {"isOuterRoom": isOuterRoom, "memberList": memberList})

    def rooms_modify_room_notice(self, instance_guid, disable=None, newFlag=None, roomId=None):
        """禁止群组成员互相添加（群聊·写操作）。

        参数:
            disable (必填) - 是否开启
            newFlag (必填) - 获取群详情roomNewFlag字段
            roomId (必填) - 群组ID
        """
        return self._call("/wecom/rooms/modify-room-notice", instance_guid, {"disable": disable, "newFlag": newFlag, "roomId": roomId})

    def rooms_modify_room_name(self, instance_guid, name=None, roomId=None):
        """修改群组名称（群聊·写操作）。

        参数:
            name (必填) - 群名称
            roomId (必填) - 群ID
        """
        return self._call("/wecom/rooms/modify-room-name", instance_guid, {"name": name, "roomId": roomId})

    def rooms_modify_room_remark_name(self, instance_guid, remarkName=None, roomId=None):
        """修改群组备注（群聊·写操作）。

        参数:
            remarkName (必填) - 群聊名称
            roomId (必填) - 群ID
        """
        return self._call("/wecom/rooms/modify-room-remark-name", instance_guid, {"remarkName": remarkName, "roomId": roomId})

    def rooms_modify_room_nickname(self, instance_guid, nickname=None, roomId=None):
        """修改群内昵称（群聊·写操作）。

        参数:
            nickname (必填) - 昵称
            roomId (必填) - 群组ID
        """
        return self._call("/wecom/rooms/modify-room-nickname", instance_guid, {"nickname": nickname, "roomId": roomId})

    def rooms_modify_room_notice_2(self, instance_guid, notice=None, roomId=None):
        """修改群公告（群聊·写操作）。

        参数:
            notice (必填) - 公告内容
            roomId (必填) - 群组ID
        """
        return self._call("/wecom/rooms/modify-room-notice-2", instance_guid, {"notice": notice, "roomId": roomId})

    def rooms_invite_room_member(self, instance_guid, isOuterRoom=None, memberList=None, roomId=None):
        """邀请或添加成员（群聊·写操作）。

        参数:
            isOuterRoom (必填)
            memberList (必填) - 成员列表
            roomId (必填) - 群组ID
        """
        return self._call("/wecom/rooms/invite-room-member", instance_guid, {"isOuterRoom": isOuterRoom, "memberList": memberList, "roomId": roomId})

    def rooms_remove_room_member(self, instance_guid, isOuterRoom=None, memberList=None, roomId=None):
        """移除群成员（群聊·写操作）。

        参数:
            isOuterRoom (必填)
            memberList (必填)
            roomId (必填)
        """
        return self._call("/wecom/rooms/remove-room-member", instance_guid, {"isOuterRoom": isOuterRoom, "memberList": memberList, "roomId": roomId})

    def rooms_get_room_qr_code(self, instance_guid, roomId=None):
        """获取群二维码（群聊·只读）。

        参数:
            roomId (必填)
        """
        return self._call("/wecom/rooms/get-room-qr-code", instance_guid, {"roomId": roomId})

    def rooms_room_add_admin(self, instance_guid, memberList=None, roomId=None):
        """添加群管理员（群聊·写操作）。

        参数:
            memberList (必填)
            roomId (必填)
        """
        return self._call("/wecom/rooms/room-add-admin", instance_guid, {"memberList": memberList, "roomId": roomId})

    def rooms_room_remove_admin(self, instance_guid, memberList=None, roomId=None):
        """取消群管理员（群聊·写操作）。

        参数:
            memberList (必填)
            roomId (必填)
        """
        return self._call("/wecom/rooms/room-remove-admin", instance_guid, {"memberList": memberList, "roomId": roomId})

    def rooms_quit_room(self, instance_guid, roomId=None):
        """退出群组（群聊·写操作）。

        参数:
            roomId (必填)
        """
        return self._call("/wecom/rooms/quit-room", instance_guid, {"roomId": roomId})

    def rooms_change_room_master(self, instance_guid, newOwnerId=None, roomId=None):
        """转让群主（群聊·写操作）。

        参数:
            newOwnerId (必填) - 新群主id
            roomId (必填) - 群id
        """
        return self._call("/wecom/rooms/change-room-master", instance_guid, {"newOwnerId": newOwnerId, "roomId": roomId})

    def rooms_dismiss_room(self, instance_guid, roomId=None):
        """解散群组（群聊·写操作）。

        参数:
            roomId (必填)
        """
        return self._call("/wecom/rooms/dismiss-room", instance_guid, {"roomId": roomId})

    def rooms_openid(self, instance_guid, corpAgentId=None, roomId=None):
        """OpenID（群聊·写操作）。

        参数:
            corpAgentId (必填) - 账号信息-查询企业资料获取
            roomId (必填) - 群组ID
        """
        return self._call("/wecom/rooms/openid", instance_guid, {"corpAgentId": corpAgentId, "roomId": roomId})

    def rooms_enable_change_room_name(self, instance_guid, enable=None, roomId=None):
        """开启群改名权限（群聊·写操作）。

        参数:
            enable (必填)
            roomId (必填)
        """
        return self._call("/wecom/rooms/enable-change-room-name", instance_guid, {"enable": enable, "roomId": roomId})

    def rooms_open_invite_confirm(self, instance_guid, isOpen=None, roomId=None, roomFlag=None):
        """开启入群确认（群聊·写操作）。

        参数:
            isOpen (必填) - 是否开启
            roomId (必填) - 群组ID
            roomFlag (可选) - 群Flag，可通过群组列表分页或群详情接口获取
        """
        return self._call("/wecom/rooms/open-invite-confirm", instance_guid, {"isOpen": isOpen, "roomId": roomId, "roomFlag": roomFlag})

    def rooms_agree_invite_by_link(self, instance_guid, joinCode=None, joinType=None):
        """通过链接接受邀请（群聊·写操作）。

        参数:
            joinCode (必填)
            joinType (必填) - 默认2，从回调处信息中获取
        """
        return self._call("/wecom/rooms/agree-invite-by-link", instance_guid, {"joinCode": joinCode, "joinType": joinType})

    def account_get_qrcode_card(self, instance_guid):
        """生成个人二维码（账号·只读）。

        """
        return self._call("/wecom/account/get-qrcode-card", instance_guid, {})

    def account_get_profile(self, instance_guid):
        """获取账号信息（账号·只读）。

        """
        return self._call("/wecom/account/get-profile", instance_guid, {})

    def account_set_profile(self, instance_guid, address=None, alias=None, email=None, gender=None, mobile=None, name=None):
        """更新账号信息（账号·写操作）。

        参数:
            address (必填) - 居住地址
            alias (必填) - 别名
            email (必填) - 邮箱地址
            gender (必填) - 1:男  2:女
            mobile (必填) - 手机号
            name (必填) - 姓名
        """
        return self._call("/wecom/account/set-profile", instance_guid, {"address": address, "alias": alias, "email": email, "gender": gender, "mobile": mobile, "name": name})

    def account_get_corp_info(self, instance_guid, corpIdList=None):
        """查询企业资料（账号·只读）。

        参数:
            corpIdList (必填) - 默认为空时，查询当前账号企业
        """
        return self._call("/wecom/account/get-corp-info", instance_guid, {"corpIdList": corpIdList})

    def messages_sync_collection_msg(self, instance_guid, limit=None, msgSeq=None):
        """个人收藏列表（消息·写操作）。

        参数:
            limit (必填)
            msgSeq (必填) - 首次传0,后续传返回值
        """
        return self._call("/wecom/messages/sync-collection-msg", instance_guid, {"limit": limit, "msgSeq": msgSeq})

    def labels_sync_label_list(self, instance_guid, currentSeq=None, labelType=None):
        """标签列表分页（标签·只读）。

        参数:
            currentSeq (必填)
            labelType (必填) - 1 企业标签  =2 个人标签
        """
        return self._call("/wecom/labels/sync-label-list", instance_guid, {"currentSeq": currentSeq, "labelType": labelType})

    def labels_contact_edit_label(self, instance_guid, opType=None, paramList=None):
        """客户标签增删（标签·写操作）。

        参数:
            opType (必填) - 1:增加成员 2:删除成员
            paramList (必填)
        """
        return self._call("/wecom/labels/contact-edit-label", instance_guid, {"opType": opType, "paramList": paramList})

    def labels_edit_label(self, instance_guid, opType=None, paramList=None):
        """个人标签增删改（标签·写操作）。

        参数:
            opType (必填) - =1 新建标签， 此时必须设置 labelName 和 labelSuperId;     =2 删除标签，此时必须设置 labelId;     =3 修改标
            paramList (必填)
        """
        return self._call("/wecom/labels/edit-label", instance_guid, {"opType": opType, "paramList": paramList})

    def moments_post_sns(self, instance_guid, content=None, mediaList=None, postType=None, visibleUserIdList=None, linkInfo=None):
        """发布朋友圈（朋友圈·写操作）。

        参数:
            content (必填)
            mediaList (必填)
            postType (必填) - 0图片/视频，1链接/视频号
            visibleUserIdList (必填) - 指定好友可见。可不传，此时全部好友可见
            linkInfo (可选) - postType=1时必填；=0时置空即可
        """
        return self._call("/wecom/moments/post-sns", instance_guid, {"content": content, "mediaList": mediaList, "postType": postType, "visibleUserIdList": visibleUserIdList, "linkInfo": linkInfo})

    def moments_delete_sns(self, instance_guid, snsId=None):
        """删除朋友圈（朋友圈·写操作）。

        参数:
            snsId (必填)
        """
        return self._call("/wecom/moments/delete-sns", instance_guid, {"snsId": snsId})

    def moments_sns_like(self, instance_guid, snsId=None, snsStatus=None):
        """点赞或取消赞（朋友圈·写操作）。

        参数:
            snsId (必填)
            snsStatus (必填) - 0点赞，1取消点赞
        """
        return self._call("/wecom/moments/sns-like", instance_guid, {"snsId": snsId, "snsStatus": snsStatus})

    def moments_sns_comment(self, instance_guid, content=None, refCommentId=None, snsId=None):
        """评论或追评（朋友圈·写操作）。

        参数:
            content (必填)
            refCommentId (必填) - 某评论的commentId
            snsId (必填)
        """
        return self._call("/wecom/moments/sns-comment", instance_guid, {"content": content, "refCommentId": refCommentId, "snsId": snsId})

    def moments_get_sns_record(self, instance_guid, minSnsId=None):
        """朋友圈互动列表分页（朋友圈·只读）。

        参数:
            minSnsId (必填)
        """
        return self._call("/wecom/moments/get-sns-record", instance_guid, {"minSnsId": minSnsId})

    def moments_get_sns_detail(self, instance_guid, snsIdList=None):
        """批量获取详情（朋友圈·只读）。

        参数:
            snsIdList (必填)
        """
        return self._call("/wecom/moments/get-sns-detail", instance_guid, {"snsIdList": snsIdList})

    def moments_upload(self, instance_guid, file_path, fileType=None):
        """上传文件（朋友圈·文件上传）。"""
        return self._upload("/wecom/moments/upload", instance_guid, file_path, {"fileType": fileType})

    def moments_delete_sns_comment(self, instance_guid, commentId=None, content=None, snsId=None):
        """删除评论（朋友圈·写操作）。

        参数:
            commentId (必填)
            content (必填)
            snsId (必填)
        """
        return self._call("/wecom/moments/delete-sns-comment", instance_guid, {"commentId": commentId, "content": content, "snsId": snsId})
