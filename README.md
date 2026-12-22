# 网页抓取

一期轻量网页抓取库：基于出站 `创建访问` 对象实现，不依赖进程、终端或 WebSocket。

- 版本：1.0.2
- 地址：`github.com/cjxpj/nebula-crawler`

## 引入

```n
$引入 网页抓取$

[f]main
页:$网页抓取.抓取 https://example.com/$
标:$网页抓取.解析HTML %页% html head title 0$
链:$网页抓取.提取 %页% https?://[^"']+$
```

## 能力

- `抓取 地址 [选项]`：选项支持 方法（GET/POST/PUT/PATCH/DELETE/HEAD/OPTIONS）、请求头（对象）、数据、超时（秒）、跟随跳转（默认 false，最多 5 跳）、编码（auto/utf-8/gbk/gb18030）；默认 UA `NebulaCrawler/1.0`。
- `抓取JSON 地址 [选项]`：抓取并校验响应为合法 JSON。
- `解析HTML 文本 [路径…]`：直接包装内置 `HTML解析`（支持 html body h1 0 这类路径与索引）。
- `提取 文本 模式`：返回全部非重叠匹配的 JSON 数组（正则上限见引擎：模式 8KiB / 输入 8MiB / 结果 16MiB）。

## 安全提示

- 关闭沙箱时 `创建访问` 可访问 `127.0.0.1` 与内网地址，存在 **SSRF 风险**；抓取用户可控地址时请开启沙箱并通过 `ALLOW_NET` 限定白名单。
- 代理走全局 `HTTP_PROXY` / `NO_PROXY`（不读取 Windows 系统代理）。
- 非流式响应上限 10MB；不跟随跳转时 3xx 响应正文原样返回，4xx/5xx 抛出带状态码的错误。
- 详见库文档：`管理面板/文档/`。
