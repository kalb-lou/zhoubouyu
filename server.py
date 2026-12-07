#!/usr/bin/env python3
"""鬊鸟静态资源服务器（生日恶搞礼物）

简单的 HTTP 服务器，带 no-cache 头确保更新即时生效。
用法：python3 server.py [端口]
默认端口：8081
"""
import http.server
import os
import sys

WEB_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8081


class ShunniaoHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def end_headers(self):
        # no-cache：确保浏览器每次都拉最新内容
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # 静默访问日志


if __name__ == '__main__':
    with http.server.ThreadingHTTPServer(('127.0.0.1', PORT), ShunniaoHandler) as httpd:
        print(f'鬊鸟服务器运行在 http://localhost:{PORT}')
        httpd.serve_forever()
