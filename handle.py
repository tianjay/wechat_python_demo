# -*- coding: utf-8 -*-
# filename: handle.py

import hashlib
import web
import receive
import reply
'''
开发者需填写AccessToken（AppSecret）、URL地址、Token，点击“检查参数并发起验证”后，调试工具会发送GET请求到URL所指的服务器，并返回相关调试信息


成功调用，打印 print(signature,timestamp,nonce,echostr)
0f846e30c4dd10bb23a3339571cf2b9aee1b26fb 1757059947 165773377 354675248907157375
handle/GET func: hashcode, signature: 0f846e30c4dd10bb23a3339571cf2b9aee1b26fb, 0f846e30c4dd10bb23a3339571cf2b9aee1b26fb
1.15.77.182:53844 - - [05/Sep/2025 16:12:27] "HTTP/1.1 GET /wx" - 200 OK
'''

class Handle(object):
    def GET(self):
        try:
            data = web.input()
            if len(data) == 0:
                return "hello, this is handle view"

            # 获取微信服务器发送的参数
            signature = data.signature
            timestamp = data.timestamp
            nonce = data.nonce
            echostr = data.echostr
            print(signature,timestamp,nonce,echostr)
            token = "8958c16443535f92828a704ea5543cf3"  # 请替换为公众平台官网基本配置中的token

            # 对参数进行排序和加密验证
            list_params = [token, timestamp, nonce]
            list_params.sort()

            # Python 3中map返回迭代器，需要转换为列表
            sha1 = hashlib.sha1()
            for param in list_params:
                sha1.update(param.encode('utf-8'))  # 需要指定编码方式
            hashcode = sha1.hexdigest()

            print(f"handle/GET func: hashcode, signature: {hashcode}, {signature}")  # Python 3的f-string语法

            # 验证成功返回echostr，否则返回空字符串
            if hashcode == signature:
                return echostr
            else:
                return ""
        except Exception as argument:  # Python 3的异常捕获语法
            return str(argument)  # 需要转换为字符串返回

    def POST(self):
        try:
            webData = web.data()
            print(f"Handle Post webdata is {webData}")
            # 后台打日志

            recMsg = receive.parse_xml(webData)
            if isinstance(recMsg, receive.Msg) and recMsg.MsgType == 'text':
                toUser = recMsg.FromUserName
                fromUser = recMsg.ToUserName
                content = "test"  # 这里可以自定义回复内容
                replyMsg = reply.TextMsg(toUser, fromUser, content)
                return replyMsg.send()
            else:
                print("暂且不处理")
                return "success"
        except Exception as argument:
            return str(argument)