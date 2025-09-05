# -*- coding: utf-8 -*-
# filename: main.py
import web
from handle import Handle
urls = (
    '/wx', 'Handle',  # 定义URL路由：访问/wx时由Handle类处理
)

# class Handle(object):
#     def GET(self):
#         return "hello, this is handle view"  # 返回字符串（Python 3中默认支持Unicode）

if __name__ == '__main__':
    app = web.application(urls, globals())
    app.run()  # 默认监听8080端口