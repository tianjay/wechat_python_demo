# -*- coding: utf-8 -*-
# filename: receive.py
import xml.etree.ElementTree as ET


def parse_xml(web_data):
    if len(web_data) == 0:
        return None
    # Python 3中web.data()返回bytes类型，需要解码
    xmlData = ET.fromstring(web_data.decode('utf-8'))
    msg_type = xmlData.find('MsgType').text
    if msg_type == 'text':
        return TextMsg(xmlData)
    elif msg_type == 'image':
        return ImageMsg(xmlData)
    # 可以在这里添加更多消息类型的处理
    else:
        return None


class Msg(object):
    def __init__(self, xmlData):
        self.ToUserName = xmlData.find('ToUserName').text
        self.FromUserName = xmlData.find('FromUserName').text
        self.CreateTime = xmlData.find('CreateTime').text
        self.MsgType = xmlData.find('MsgType').text
        self.MsgId = xmlData.find('MsgId').text if xmlData.find('MsgId') is not None else None


class TextMsg(Msg):
    def __init__(self, xmlData):
        super().__init__(xmlData)  # 使用super()调用父类构造函数
        self.Content = xmlData.find('Content').text  # Python 3中无需额外编码


class ImageMsg(Msg):
    def __init__(self, xmlData):
        super().__init__(xmlData)
        self.PicUrl = xmlData.find('PicUrl').text
        self.MediaId = xmlData.find('MediaId').text
