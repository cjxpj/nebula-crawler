import json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def _send(self, code, body, ctype='text/html; charset=utf-8', extra=None):
        if isinstance(body, str): body = body.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        if extra:
            for k, v in extra.items(): self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)
    def _handle(self):
        ln = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(ln) if ln else b''
        p = self.path.split('?')[0]
        if p == '/ok':
            html = '<html><head><title>测试页面</title></head><body><h1>你好</h1><p>链接 <a href="https://example.com/a">A</a></p><h1>第二</h1></body></html>'
            self._send(200, html)
        elif p == '/gbk':
            html = '<html><head><title>中文GBK</title></head><body>编码测试：汉字</body></html>'
            self._send(200, html.encode('gbk'), 'text/html; charset=gbk')
        elif p == '/nohdr-gbk':
            html = '<html><body>没有响应头声明</body></html>'
            self._send(200, html.encode('gbk'), 'text/html')
        elif p == '/bom':
            html = '\ufeff<html><body>带BOM</body></html>'
            self._send(200, html.encode('utf-8'), 'text/html')
        elif p == '/json':
            self._send(200, json.dumps({'名称': '甲', '值': 12}, ensure_ascii=False), 'application/json; charset=utf-8')
        elif p == '/redirect':
            self._send(302, '', 'text/plain', {'Location': '/ok'})
        elif p == '/status404':
            self._send(404, 'not found', 'text/plain')
        elif p == '/echo':
            data = {'method': self.command, 'body': body.decode('utf-8', 'replace'), 'ua': self.headers.get('User-Agent', ''), 'x': self.headers.get('X-Test', '')}
            self._send(200, json.dumps(data, ensure_ascii=False), 'application/json; charset=utf-8')
        else:
            self._send(404, 'not found', 'text/plain')
    do_GET = _handle
    do_POST = _handle
    do_PUT = _handle
    do_HEAD = _handle

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 19091
    ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
