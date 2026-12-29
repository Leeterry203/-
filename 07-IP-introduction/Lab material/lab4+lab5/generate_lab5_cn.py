from __future__ import annotations

import html
import subprocess
from pathlib import Path


TMP = Path(r"C:\Users\Leeterry\Desktop\base_code\tmp\lab5_translation")
OUT = Path(r"C:\Users\Leeterry\Desktop\Lab5_Chinese")
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body {
    color: #111111;
    font-family: "Microsoft YaHei", "DengXian", "SimHei", sans-serif;
    font-size: 9.4pt;
    line-height: 1.58;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}
.page {
    position: relative;
    width: 210mm;
    height: 297mm;
    overflow: hidden;
    background: #fff;
    page-break-after: always;
    break-after: page;
}
.page:last-child { page-break-after: auto; break-after: auto; }
.bg {
    position: absolute;
    left: 0;
    top: 0;
    width: 210mm;
    height: 297mm;
}
.cover-mask {
    position: absolute;
    left: 11mm;
    top: 149mm;
    width: 116mm;
    height: 88mm;
    background: #fff;
}
.cover-tail-mask {
    position: absolute;
    left: 120mm;
    top: 162mm;
    width: 60mm;
    height: 19mm;
    background: #fff;
}
.cover-text {
    position: absolute;
    left: 17mm;
    top: 152mm;
    width: 128mm;
    color: #061450;
}
.cover-code {
    color: #0067a7;
    font: 700 10.5pt "Arial", sans-serif;
    letter-spacing: 0.15pt;
}
.cover-title {
    margin-top: 4.3mm;
    font: 700 25pt "SimHei", sans-serif;
    line-height: 1.16;
}
.cover-rule {
    margin-top: 4mm;
    width: 74mm;
    height: 1.9mm;
    background: #a40055;
}
.cover-subtitle {
    margin-top: 5.3mm;
    color: #791c37;
    font: 700 16pt "SimHei", sans-serif;
}
.cover-meta {
    margin-top: 13mm;
    color: #071a68;
    font: 700 11pt "Microsoft YaHei", sans-serif;
    line-height: 1.85;
}
.copyright-mask {
    position: absolute;
    left: 13mm;
    top: 166mm;
    right: 13mm;
    bottom: 10mm;
    background: #fff;
}
.copyright-text {
    position: absolute;
    left: 19mm;
    top: 172mm;
    right: 18mm;
    color: #111;
    font-size: 9.1pt;
    line-height: 1.58;
}
.copyright-text h2 {
    margin: 0 0 3mm;
    color: #111;
    font: 700 12pt "Microsoft YaHei", sans-serif;
}
.copyright-text p { margin: 0 0 2.1mm; }
.copyright-text .name-line { margin-bottom: 3.2mm; }
.contents-content {
    position: absolute;
    left: 20mm;
    right: 20mm;
    top: 28mm;
}
.contents-title {
    margin: 0;
    color: #061450;
    font: 700 22pt "SimHei", sans-serif;
}
.contents-rule {
    margin: 4mm 0 19mm;
    height: 1.1pt;
    background: #a40055;
}
.contents-heading {
    margin: 0 0 15mm;
    color: #061450;
    font: 700 11.5pt "Microsoft YaHei", sans-serif;
}
.toc-row {
    display: grid;
    grid-template-columns: 1fr 15mm;
    align-items: end;
    margin: 0 0 8.5mm;
    font-size: 9.6pt;
}
.toc-row .dots {
    grid-column: 1 / 3;
    border-bottom: 0.35mm dotted #777;
    margin-bottom: 0.8mm;
}
.toc-row .toc-name { position: relative; background: white; padding-right: 2mm; }
.toc-row .toc-page { text-align: right; }
.doc-header {
    position: absolute;
    left: 20mm;
    right: 20mm;
    top: 9mm;
    height: 9mm;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    border-bottom: 0.65mm solid #a40055;
    color: #061450;
    font: 700 8.5pt "Microsoft YaHei", sans-serif;
}
.doc-header .right { color: #061450; }
.doc-footer {
    position: absolute;
    left: 0;
    right: 0;
    bottom: 7mm;
    text-align: center;
    color: #111;
    font: 8.5pt "Microsoft YaHei", sans-serif;
}
.doc-content {
    position: absolute;
    left: 20mm;
    right: 20mm;
    top: 23mm;
    bottom: 16mm;
}
.small { font-size: 8.7pt; line-height: 1.5; }
.tight p { margin-bottom: 1.5mm; }
p { margin: 0 0 2.7mm; text-align: justify; text-justify: inter-ideograph; }
h1 {
    margin: 7mm 0 4.5mm;
    color: #061450;
    font: 700 18pt "SimHei", sans-serif;
    line-height: 1.2;
}
h1.first { margin-top: 1mm; }
h1 .rule, .title-rule {
    display: block;
    width: 100%;
    height: 0.9pt;
    margin-top: 3.1mm;
    background: #061450;
}
h2 {
    margin: 6.5mm 0 2.8mm;
    color: #a40055;
    font: 700 12.5pt "SimHei", sans-serif;
    line-height: 1.3;
}
h3 {
    margin: 4.8mm 0 1.8mm;
    color: #061450;
    font: 700 10.2pt "Microsoft YaHei", sans-serif;
    line-height: 1.35;
}
.subtitle {
    margin: -1.5mm 0 5mm;
    color: #a40055;
    font: 700 12.5pt "SimHei", sans-serif;
}
.lead { margin-bottom: 4mm; }
.muted { color: #555; }
.navy { color: #061450; }
.pink { color: #a40055; }
b, strong { font-weight: 700; }
code, .code-inline {
    font-family: "Consolas", monospace;
    font-size: 0.94em;
    color: #111;
}
pre {
    margin: 2.4mm 0 3mm;
    padding: 3mm 3.5mm;
    overflow: hidden;
    color: #e9eee9;
    background: #101713;
    border-radius: 2.4mm;
    font: 7.9pt/1.42 "Consolas", monospace;
    white-space: pre-wrap;
    word-break: break-word;
}
pre.light {
    color: #22322c;
    background: #f4f5f4;
    border: 0.3mm solid #e2e4e2;
}
pre code {
    color: inherit;
    background: transparent;
    font: inherit;
}
.terminal-title {
    margin-top: 3mm;
    padding: 1.3mm 3mm;
    color: #d9d9d9;
    background: #101713;
    border-radius: 2.3mm 2.3mm 0 0;
    font: 7pt "Consolas", monospace;
}
.terminal-title + pre { margin-top: 0; border-radius: 0 0 2.3mm 2.3mm; }
.table {
    width: 100%;
    border-collapse: collapse;
    margin: 2.3mm 0 4mm;
    font-size: 8.8pt;
    line-height: 1.42;
}
.table th {
    padding: 1.9mm 2mm;
    color: #fff;
    background: #061450;
    border-bottom: 0.45mm solid #061450;
    text-align: left;
    font-weight: 700;
}
.table td {
    padding: 1.7mm 2mm;
    border-bottom: 0.3mm solid #333;
    vertical-align: top;
}
.table.compact td, .table.compact th { padding: 1.2mm 1.5mm; }
.table .center { text-align: center; }
.rule-table td { border-bottom: 0.3mm solid #222; }
.rule-table th { background: #fff; color: #061450; border-bottom: 0.35mm solid #061450; }
.two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5mm;
}
.three-col {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 3.5mm;
}
.card {
    padding: 3mm 3.5mm;
    border: 0.35mm solid #9c9c9c;
    border-radius: 1.2mm;
    background: #fafafa;
}
.card h3 { margin-top: 0; }
.callout {
    margin: 3.5mm 0 4mm;
    border: 0.35mm solid #1e4336;
    overflow: hidden;
}
.callout-title {
    padding: 2mm 3.2mm;
    color: #fff;
    background: #1e4336;
    font-weight: 700;
}
.callout-body {
    padding: 2.7mm 3.4mm 1.2mm;
    background: #f3f5f2;
}
.next-callout { border-color: #a40055; }
.next-callout .callout-title { background: #8b344b; }
.next-callout .callout-body { background: #f7edf0; }
.blue-callout { border-color: #061450; }
.blue-callout .callout-title { background: #061450; }
.blue-callout .callout-body { background: #eff2f7; }
.checkpoint-title {
    display: inline-block;
    margin-top: 4mm;
    padding: 1.4mm 3mm;
    color: #fff;
    background: #07165e;
    border-radius: 2mm;
    font-weight: 700;
}
.bullets { margin: 1.5mm 0 3mm; padding-left: 5.2mm; }
.bullets li { margin: 0 0 1.25mm; padding-left: 0.6mm; }
.number-list { margin: 1.4mm 0 3mm; padding-left: 6mm; }
.number-list li { margin: 0 0 1.7mm; padding-left: 0.7mm; }
.fine { font-size: 8.2pt; line-height: 1.46; }
.nowrap { white-space: nowrap; }
.flow {
    margin: 4mm 0;
    padding: 4mm;
    background: #f7f8fb;
    border: 0.35mm solid #d7dce8;
}
.flow-row {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 3mm;
    margin: 3mm 0;
}
.flow-box {
    min-width: 32mm;
    padding: 2.5mm 2mm;
    text-align: center;
    border: 0.35mm solid #8e9bb6;
    background: #fff;
    font-size: 8.5pt;
    line-height: 1.35;
}
.flow-box.starter { background: #eef3fb; border-color: #07165e; }
.flow-box.work { background: #fff; }
.flow-arrow { color: #061450; font-size: 14pt; }
.merge-diagram {
    margin: 3mm 0 4mm;
    padding: 3.4mm;
    background: #f7f8fb;
    border: 0.35mm solid #d7dce8;
}
.node-row {
    display: flex;
    align-items: center;
    gap: 2mm;
    margin: 2mm 0;
    font-size: 8.4pt;
}
.node {
    padding: 1.2mm 2mm;
    border: 0.35mm solid #07165e;
    background: #fff;
    min-width: 12mm;
    text-align: center;
}
.node.meta { background: #f5edf1; border-color: #a40055; }
.arrow { color: #07165e; font-weight: 700; }
.kv-list { display: grid; grid-template-columns: 31mm 1fr; gap: 1.4mm 3mm; margin: 2mm 0 3mm; }
.kv-list .k { color: #061450; font-weight: 700; }
.tag {
    display: inline-block;
    padding: 0.5mm 1.5mm;
    color: #061450;
    background: #eef2fb;
    border: 0.25mm solid #b9c4dd;
    font-size: 8.2pt;
}
"""


def code(text: str, terminal: bool = False, light: bool = False) -> str:
    escaped = html.escape(text.strip("\n"))
    cls = "light" if light else ""
    pre = f'<pre class="{cls}">{escaped}</pre>'
    if terminal:
        pre = (
            '<div class="terminal-title">'
            '<span style="color:#ff5f57">●</span> '
            '<span style="color:#febc2e">●</span> '
            '<span style="color:#28c840">●</span>'
            f"</div>{pre}"
        )
    return pre


def callout(title: str, body: str, kind: str = "next") -> str:
    return (
        f'<div class="callout {kind}-callout">'
        f'<div class="callout-title">{title}</div>'
        f'<div class="callout-body">{body}</div>'
        "</div>"
    )


def table(headers: list[str], rows: list[list[str]], cls: str = "") -> str:
    head = "".join(f"<th>{cell}</th>" for cell in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    return f'<table class="table {cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def doc_page(title: str, page_no: int | str, content: str) -> str:
    return f"""
<section class="page">
  <div class="doc-header"><span>程序设计导论</span><span class="right">{title}</span></div>
  <div class="doc-content">{content}</div>
  <div class="doc-footer">{page_no}</div>
</section>
"""


def cover_image(kind: str) -> str:
    return f'<img class="bg" src="assets/{kind}-01.png" alt="">'


def copyright_page(kind: str) -> str:
    return f"""
<section class="page">
  <img class="bg" src="assets/{kind}-02.png" alt="">
  <div class="copyright-mask"></div>
  <div class="copyright-text">
    <h2>版权与使用许可</h2>
    <p>版权所有 © 2026 电子科技大学格拉斯哥海南学院，保留所有权利。</p>
    <p>《程序设计导论实验手册》2026-2027 学年第一学期版</p>
    <div class="name-line"><b>作者：</b>王梓阳；谢双阳</div>
    <div class="name-line"><b>贡献者：</b>李思航；刘晓宇；雷成名；陆航通；刘吉安；张梦</div>
    <div class="name-line"><b>课程协调人：</b>Mark Butala；Syed M. Raza</div>
    <p>本手册仅用于经授权的教学与学习。除适用法律允许的情形外，未经电子科技大学格拉斯哥海南学院事先书面许可，不得以任何形式复制、改编、发布、传播或存储本手册的任何部分，也不得将其用于其他用途。</p>
  </div>
</section>
"""


def contents_page(items: list[tuple[str, int]], heading: str) -> str:
    rows = "".join(
        f'<div class="toc-row"><div class="dots"></div>'
        f'<div class="toc-name">{name}</div><div class="toc-page">{page}</div></div>'
        for name, page in items
    )
    return f"""
<section class="page">
  <div class="contents-content">
    <h1 class="contents-title">目录</h1>
    <div class="contents-rule"></div>
    <div class="contents-heading">{heading}</div>
    {rows}
  </div>
</section>
"""


EXERCISE_EXERCISE_INTRO = """
<h1 class="first">Lab 5 实验单<span class="rule"></span></h1>
<div class="subtitle">秘密信使：合并数据包</div>
<p class="lead">你将分四个阶段构建一个接收端。起始代码会调用记录解析器，以及你在 Lab 4 中完成的解密函数。</p>
""" + table(
    ["任务", "函数或文件", "目的"],
    [
        ["A1、A5", "receiver.h", "定义节点类型；声明相关函数"],
        ["A2", "append_packet", "创建一个节点并追加到链表末尾"],
        ["A3", "find_packet", "按 sequence 查找节点"],
        ["A4", "free_packets", "释放整条链表并将其头指针清空"],
        ["B", "merge_packets", "合并两条按顺序排列的链表"],
        ["C1", "load_packets", "读取文件并追加数据包"],
        ["C2", "save_message", "打开、写入并关闭输出文件"],
        ["D", "main", "加载、合并、保存并清理"],
    ],
    "compact",
) + """
<div class="callout blue-callout"><div class="callout-title">样例</div><div class="callout-body">
<p>使用密钥 <code>KEY</code> 时，接收端应恢复出 20 个字节，末尾没有换行：</p>
<p><code>Meet at the library.</code></p>
</div></div>
<h3>本地文件布局</h3>
<div class="two-col">
  <div class="card"><b class="navy">lab4/</b><br>练习 A-B 使用你完成的 <code>courier.h</code> 和提供的 <code>cipher.h</code>；练习 C-D 还要使用你完成的 <code>cipher.c</code>，以及提供的 <code>support.c</code> 与 <code>support.h</code>。</div>
  <div class="card"><b class="navy">lab5/</b><br>从 <code>lab5/</code> 目录运行 <code>commands.txt</code> 中的命令。一次只运行一条；使用 macOS zsh 的 <code>clang</code> 或 Windows MSYS2 UCRT64 Bash 的 <code>gcc</code>。</div>
</div>
<p class="fine muted">请从 VS Code 中的 commands.txt 复制命令，不要从 PDF 复制，以免换行造成错误。</p>
<h3>提交七个文件</h3>
<ul class="bullets">
<li><code>lab4/</code>：你完成的 <code>courier.h</code>。</li>
<li><code>lab5/</code>：<code>receiver.h</code>、<code>collect.c</code>、<code>merge.c</code>、<code>receive.c</code>、<code>receiver_io.c</code>、<code>receiver_io.h</code>。</li>
</ul>
<p>评测环境会提供其余文件。你需要补全标记的参数列表；<code>save_message</code> 和 <code>main</code> 的参数已经给出。测试、解析器和解密调用都不得改动。</p>
<p><b>输入保证：</b>两个文件都包含相互匹配的 META 记录；每个文件中的 DATA sequence 严格递增；sequence 相同的两个数据包内容完全一致；两个文件合起来包含一条完整消息，所有记录和校验和都有效。</p>
"""


EXERCISE_A = """
<h1 class="first">练习 A：创建、查找与释放<span class="rule"></span></h1>
<p>先阅读学习指南第 1-2 节并完成检查点 1。在 <code>receiver.h</code> 中定义节点类型（A1），在 <code>collect.c</code> 中实现三个函数（A2-A4），再回到头文件中声明它们（A5）。完成 A1-A5 后运行测试。</p>
<h2>A1. 在头文件中定义节点类型</h2>
<p>补全 <code>receiver.h</code> 中 A1 的 TODO，写出完整的 <code>typedef struct</code>。结构体标签和 typedef 名称都使用 <code>PacketNode</code>，成员顺序必须如下：</p>
<ul class="bullets">
<li><code>packet</code>：一个 Lab 4 的 <code>DataPacket</code>。</li>
<li><code>next</code>：指向相同结构体类型另一个节点的指针。</li>
</ul>
<p>保留 include guard 和已有 include。所有包含该头文件的源文件都需要这个类型，因此不要把它放进 <code>collect.c</code>。函数声明放在 A5。</p>
<pre><code>typedef struct PacketNode {
    DataPacket packet;
    struct PacketNode *next;
} PacketNode;</code></pre>
<h2>A2. 追加一个数据包</h2>
<p><b>函数：</b><code>append_packet</code>；返回类型为 <code>Result</code>，即 Lab 4 的 <code>cipher.h</code> 中定义的状态枚举。</p>
<p><b>输入：</b>调用者拥有的链表，可能为空；以及指向只读 <code>DataPacket</code> 的指针。</p>
<p><b>要求：</b>使用 <code>malloc</code> 分配一个节点，复制整个数据包，并将 <code>next</code> 设为 <code>NULL</code>。如果原链表为空，更新调用者的头指针；否则只修改旧尾节点的 <code>next</code>。原数据包、已有节点地址和数据包内容都不能改变。成功时返回 <code>RESULT_OK</code>；分配失败时保持链表不变并返回 <code>RESULT_MEMORY</code>。</p>
<p>例如，把 0 和 2 依次追加到空链表，得到 <code>0 -&gt; 2</code>。修改原数据包不能影响链表中保存的副本。为了找尾节点，可以遍历链表；不需要保存 tail，也不需要检查顺序。</p>
<h2>A3. 查找数据包</h2>
<p><b>函数：</b><code>find_packet</code>；返回类型为 <code>PacketNode *</code>。</p>
<p><b>输入：</b>可能为空的链表，以及一个 <code>unsigned int sequence</code>。</p>
<p><b>要求：</b>沿 <code>next</code> 链接前进，返回第一个 sequence 匹配的节点地址；找不到时返回 <code>NULL</code>。不能修改链表，也不能分配或释放内存。返回的节点只是借用给调用者，所有权不转移。</p>
<p>例如，在 <code>0 -&gt; 2 -&gt; 5</code> 中查找 sequence 2，返回中间节点；查找 1 返回 <code>NULL</code>。链表本身保持不变。</p>
"""


EXERCISE_A_CONT = """
<h2>A4. 释放链表</h2>
<p><b>函数：</b><code>free_packets</code>；返回类型为 <code>void</code>。</p>
<p><b>输入：</b>调用者拥有的堆链表头指针，链表可能为空。</p>
<p><b>要求：</b>依次保存每个节点的 <code>next</code>，然后每个节点只释放一次。最后把调用者的头指针设为 <code>NULL</code>。空链表是合法输入，对已经清空的头指针再次调用也应当安全。</p>
<p>例如，释放 <code>0 -&gt; 2</code> 后，两个节点都被释放，头指针变为 <code>NULL</code>。</p>
<h2>A5. 在头文件中声明三个函数</h2>
<p>补全 <code>receiver.h</code> 的 A5 TODO，在节点类型之后、include guard 结束之前声明 <code>append_packet</code>、<code>find_packet</code> 和 <code>free_packets</code>。参数顺序和 <code>const</code> 必须与 A2-A4 的定义一致，每条声明以分号结束，函数体仍留在 <code>collect.c</code>。合并函数的声明会在练习 B 中补上。</p>
<pre><code>Result append_packet(PacketNode **head, const DataPacket *packet);
PacketNode *find_packet(PacketNode *head, unsigned int sequence);
void free_packets(PacketNode **head);</code></pre>
<div class="callout blue-callout"><div class="callout-title">测试练习 A</div><div class="callout-body">
<p>完成 A1-A5 后再测试，因为测试代码需要节点类型和函数声明。测试会检查复制、追加、查找、缺失数据包、空链表和内存释放，并使用测试分配器模拟分配失败。练习 A-B 始终使用 <code>malloc</code> 和 <code>free</code>。</p>
</div></div>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>gcc -Wall -Wextra -std=c11 -DTEST_ALLOCATOR test_collect.c test_alloc.c collect.c -o test_collect.exe
./test_collect.exe</pre>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>PASS Lab 5 Exercise A</pre>
"""


EXERCISE_B = """
<h1 class="first">练习 B：合并链表<span class="rule"></span></h1>
<p>练习 A 通过后，阅读学习指南第 3 节。在 <code>receiver.h</code> 中声明 <code>merge_packets</code>，并在 <code>merge.c</code> 中实现它。练习 B 单独通过后，再进入练习 C。</p>
<p><b>函数：</b><code>merge_packets</code>；返回类型为 <code>void</code>。</p>
<p><b>目标：</b>合并两条有序链表，每个 sequence 只保留一个节点。例如 <code>0 -&gt; 2</code> 和 <code>1 -&gt; 2</code> 合并为 <code>0 -&gt; 1 -&gt; 2</code>，其中重复的 sequence 2 节点会被释放。</p>
<p><b>输入：</b>两条堆链表；节点不共享；目标头指针为空。三个头变量彼此独立。每条输入都严格按 sequence 递增，可能为空。相同 sequence 的两个数据包内容完全一致。</p>
<h3>要求</h3>
<ol class="number-list">
<li>比较两条链表的首部 sequence，把较小者追加到结果。若 sequence 相同，保留左侧节点并释放右侧节点。</li>
<li>持续处理，直到两条输入都为空。若其中一条先空，把另一条剩余的整段链接到结果末尾。</li>
<li>复用原有节点。不要分配节点、复制数据包，也不要比较 payload 或 checksum。</li>
<li>最终把两个输入头都设为 <code>NULL</code>。结果包含所有保留节点，顺序递增，并以 <code>NULL</code> 结束。两个空输入产生空结果。</li>
<li>维护结果尾指针，使每个节点只处理一次，总时间复杂度为 O(n+m)。</li>
</ol>
<h2>示例：哪些节点会保留？</h2>
<p><code>A:2</code> 表示文件 A 中包含数据包 2 的节点；<code>B:2</code> 是另一个内容完全相同但地址不同的节点。</p>
<div class="merge-diagram">
  <div class="node-row"><b>开始时</b><span class="node">A:0</span><span class="arrow">-&gt;</span><span class="node">A:2</span><span style="width:10mm"></span><span class="node">B:1</span><span class="arrow">-&gt;</span><span class="node">B:2</span><span style="width:10mm"></span><span class="node meta">空</span></div>
  <div class="node-row"><b>第 1 步</b>保留 A:0：<span class="node meta">A:0</span><span style="width:4mm"></span><span class="node">A:2</span><span style="width:10mm"></span><span class="node">B:1</span><span class="arrow">-&gt;</span><span class="node">B:2</span></div>
  <div class="node-row"><b>第 2 步</b>保留 B:1：<span class="node meta">A:0</span><span class="arrow">-&gt;</span><span class="node meta">B:1</span><span style="width:10mm"></span><span class="node">A:2</span><span style="width:10mm"></span><span class="node">B:2</span></div>
  <div class="node-row"><b>最后</b><span class="node meta">A:0</span><span class="arrow">-&gt;</span><span class="node meta">B:1</span><span class="arrow">-&gt;</span><span class="node meta">A:2</span><span style="width:10mm"></span><b>释放 B:2</b></div>
</div>
<p>“移动”节点指的是修改链接，节点地址不变。函数只修改链表，不打印内容，也不写文件。最终 main 会释放结果中的三个节点。</p>
"""


EXERCISE_B_TEST = """
<h2>测试练习 B</h2>
<p>测试会覆盖空输入、交错与重复 sequence、剩余链段、保留节点的地址、输入头清空和内存释放。</p>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>gcc -Wall -Wextra -std=c11 -DTEST_ALLOCATOR test_merge.c test_alloc.c collect.c merge.c -o test_merge.exe
./test_merge.exe</pre>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>PASS Lab 5 Exercise B</pre>
"""


EXERCISE_C = """
<h1 class="first">练习 C：读取并保存文件<span class="rule"></span></h1>
<p>阅读学习指南第 4 节并完成检查点 2。补全 <code>receiver_io.c</code> 中的文件操作和追加调用。起始代码已经提供 DATA 读取循环、解析、解密调用和部分链表清理；请在练习 D 之前先测试 C1-C2。</p>
<h2>C1. 从文本文件加载数据包</h2>
<p><b>函数：</b><code>load_packets</code>；返回类型为 <code>Result</code>。在 <code>receiver_io.h</code> 中补全参数和声明。根据已有函数体与 <code>test_io.c</code>，可以确定参数 <code>path</code> 和 <code>head</code> 的类型。</p>
<p><b>输入：</b>输入路径，以及空链表头指针的地址。</p>
<p><b>要求：</b>以读取模式打开文件并检查指针；使用 <code>fgets</code> 读取第一行 META；对每个解析出的 DATA 数据包调用追加函数并记录状态；无论成功或失败，只关闭一次文件流。如果第一行无法读取，把结果设为 <code>RESULT_FORMAT</code>。打开或关闭失败返回 <code>RESULT_IO</code>。保留给定的 while 条件，它会继续读取后续行，直到文件结束或错误。解析、读取错误和部分链表清理由起始代码负责。</p>
<p>例如，加载 <code>fixtures/a.txt</code> 后会得到 <code>0 -&gt; 2</code> 并返回 <code>RESULT_OK</code>。META 不会创建节点。路径不存在时返回 <code>RESULT_IO</code>，并保持头指针为 <code>NULL</code>。</p>
<h2>C2. 保存恢复出的消息</h2>
<p><b>函数：</b><code>save_message</code>；返回类型为 <code>Result</code>。参数和声明已经给出。</p>
<p><b>输入：</b>输出路径、链表头、密钥字节和密钥长度。链表只是借用，不能修改或释放。</p>
<p><b>要求：</b>以 <code>"wb"</code> 模式打开文件并检查失败；在给定循环中使用 <code>fwrite</code> 从 <code>plain</code> 精确写入 <code>count</code> 个字节；最后关闭文件流一次。写入数量不足时立即停止循环。任何文件失败返回 <code>RESULT_IO</code>，否则返回 <code>RESULT_OK</code>。解密代码保持不变。</p>
<p>例如，使用密钥 <code>KEY</code> 保存 <code>0 -&gt; 1 -&gt; 2</code> 时，会精确写出 20 字节的 <code>Meet at the library.</code>，末尾不添加换行。空链表创建空文件。写入失败时仍要关闭文件流，因此磁盘上可能保留一个不完整文件。</p>
"""


EXERCISE_C_TEST = """
<h2>在练习 D 之前测试 C1-C2</h2>
<p>测试会覆盖路径不存在、分配失败、数据包顺序、精确字节数、覆盖旧内容以及空消息。此时还不需要完成 <code>main</code>。</p>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>gcc -Wall -Wextra -std=c11 -DTEST_ALLOCATOR test_io.c test_alloc.c receiver_io.c collect.c ../lab4/cipher.c ../lab4/support.c -o test_io.exe
./test_io.exe</pre>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>PASS Lab 5 Exercise C1-C2</pre>
"""


EXERCISE_D = """
<h1 class="first">练习 D：完成接收端<span class="rule"></span></h1>
<h3>main 的流程</h3>
<p>补全 <code>receive.c</code> 中的蓝色步骤；灰色步骤已经提供。</p>
<div class="flow">
  <div class="flow-row">
    <div class="flow-box starter">检查命令行参数</div><span class="flow-arrow">-&gt;</span>
    <div class="flow-box work">声明三个空链表及 result<br>加载文件 A</div><span class="flow-arrow">-&gt;</span>
    <div class="flow-box work">加载文件 B</div>
  </div>
  <div class="flow-row">
    <div class="flow-box work">合并、解密并保存</div><span class="flow-arrow">-&gt;</span>
    <div class="flow-box work">释放所有三个链表</div><span class="flow-arrow">-&gt;</span>
    <div class="flow-box starter">打印结果并返回</div>
  </div>
  <p class="small muted" style="text-align:center;margin:0">参数无效时打印用法或 INVALID 并返回失败；加载失败时跳过后续处理，但仍执行清理。</p>
</div>
<p><b>函数：</b><code>main</code>；返回类型为 <code>int</code>。参数、参数检查、最终输出和返回语句已经给出。补全中间 TODO，不要把 <code>main</code> 加到 <code>receiver.h</code>。</p>
<p><b>输入：</b><code>argv[1]</code> 至 <code>argv[4]</code> 分别是两个输入路径、输出路径和密钥。每一条 DATA 行都会变成一个节点。程序不读取键盘输入。</p>
<p><b>已有检查：</b>参数数量错误时打印用法；空密钥，或输出路径与任一输入路径字符串完全相同，会打印 <code>RESULT INVALID</code>。这些情况都在打开文件之前退出。</p>
<p><b>注意：</b>请使用新的输出文件名。<code>a.txt</code> 和 <code>./a.txt</code> 可能指向同一个文件，而现有的字符串比较无法识别这种情况。</p>
"""


EXERCISE_D_CONT = """
<h2>调用文件函数并检查返回值</h2>
<p>文件函数返回 <code>cipher.h</code> 中定义的 <code>Result</code>。继续下一步前必须检查返回值。这些值是 C 常量，不是要打印的字符串。</p>
""" + table(
    ["返回值", "含义"],
    [
        ["<code>RESULT_OK</code>", "操作成功。"],
        ["<code>RESULT_IO</code>", "文件无法打开、读取、写入或关闭。"],
        ["<code>RESULT_MEMORY</code>", "节点分配失败。"],
        ["<code>RESULT_FORMAT</code>", "某条输入记录无法解析。"],
    ],
    "compact",
) + """
<p>起始解析器已经能够报告格式错误。你的 <code>main</code> 只需要检查返回状态，不需要重复执行文件操作。</p>
<h3>使用 C1-C2 中完成的函数</h3>
<ul class="bullets">
<li><code>load_packets</code>：传入输入路径和空链表头的地址。它返回 <code>Result</code>。失败时会释放已创建的部分链表，并保持头指针为空。</li>
<li><code>save_message</code>：传入输出路径、合并后的头指针、密钥字节和密钥长度。它负责解密并保存，但不会释放节点，最后返回 <code>Result</code>。密钥长度用 <code>strlen</code> 获取，并把密钥指针转换为 <code>const unsigned char *</code>。</li>
</ul>
<h3>补全中间流程</h3>
<ol class="number-list">
<li>声明三个空链表头和一个名为 <code>result</code> 的 <code>Result</code> 变量；给定的结尾代码会使用这个变量名。</li>
<li>加载文件 A，把状态存入 <code>result</code>。只有 A 成功时才加载 B，并更新 <code>result</code>。</li>
<li>如果两次加载都成功，就合并并保存，把保存状态存入 <code>result</code>。任一次加载失败时，跳过合并和保存，使已有目标文件保持不变。</li>
<li>在进入给定结尾代码之前释放三个链表，即使中间步骤失败也必须清理。每个文件函数会自行关闭文件流。</li>
</ol>
<p><b>给定结尾代码：</b>它用 <code>result_name</code> 转换状态，打印一行结果，并只在 <code>RESULT_OK</code> 时返回成功。如果 A 加载成功而 B 无法打开，应释放 A 的节点并保留 <code>RESULT_IO</code>，结尾只打印 <code>RESULT IO</code>，不要添加其他结果行。</p>
<p><b>额外检查：</b>按 commands.txt 运行，把 <code>complete.txt</code> 与它自身一起处理，得到相同的 20 字节明文；再把 <code>empty.txt</code> 与自身一起处理，应生成空输出。两次都应报告 <code>RESULT OK</code>。还应测试第二个输入不存在的情况：释放第一条链表，报告 <code>RESULT IO</code>，并保持目标文件不变。</p>
"""


EXERCISE_BUILD = """
<h1 class="first">构建并测试接收端<span class="rule"></span></h1>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>gcc -Wall -Wextra -std=c11 receive.c receiver_io.c collect.c merge.c ../lab4/cipher.c ../lab4/support.c -o receive.exe
./receive.exe fixtures/a.txt fixtures/b.txt recovered.txt KEY</pre>
<h3>预期终端输出</h3>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>RESULT OK</pre>
<p><code>recovered.txt</code> 必须精确包含 <code>Meet at the library.</code>，末尾不能有换行。请把它与 <code>fixtures/original.txt</code> 按字节比较。文件中应当是明文，而不是 DATA 行或十六进制文本。</p>
<h3>失败示例</h3>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>$ ./receive.exe fixtures/not_found.txt fixtures/b.txt recovered.txt KEY
RESULT IO
$ ./receive.exe
Usage: receive a.txt b.txt output.txt key
$ ./receive.exe fixtures/a.txt fixtures/b.txt recovered.txt ""
RESULT INVALID</pre>
<p>这些失败运行必须保持目标文件不变。使用 commands.txt 中的命令比较输出字节、检查退出状态，并确认加载失败时不会破坏已有输出。</p>
"""


EXERCISE_MILESTONE = """
<h1 class="first">完成里程碑：写给你的一封信<span class="rule"></span></h1>
<p>你的接收端已经通过测试并恢复了样例消息。现在可以读取 GTA 团队留下的一封信。</p>
<p><code>fixtures/</code> 目录中的 <code>milestone_a.txt</code> 与 <code>milestone_b.txt</code> 包含一条更长的消息，使用密钥 <code>Glasgow</code>（大写 G）加密。两个文件中的 sequence 交错出现，并且有一个数据包同时存在于两边。可直接复用练习 D 的加载、合并、保存和释放流程，不需要新增函数。</p>
<p>在 <code>base_code/lab5/</code> 中运行练习 D 生成的可执行文件：</p>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>./receive.exe fixtures/milestone_a.txt fixtures/milestone_b.txt milestone.txt Glasgow</pre>
<h3>预期终端输出</h3>
<div class="terminal-title"><span style="color:#ff5f57">●</span> <span style="color:#febc2e">●</span> <span style="color:#28c840">●</span></div>
<pre>RESULT OK</pre>
<p>在 VS Code 中打开 <code>milestone.txt</code>，确认段落和最后的署名清晰可读，并把这份文件留作整个 Lab 系列的完成纪念。</p>
"""


GUIDE_INTRO = """
<h1 class="first">Lab 5 学习指南<span class="rule"></span></h1>
<div class="subtitle">秘密信使：合并数据包（接收端）</div>
<h2>简介：从 Lab 4 继续</h2>
<p>在冬季聚会上，现在轮到你读取秘密消息。主持人交给你的两个信封分别装着卡片 0、2 和卡片 1、2。卡片 1 补上了空缺，而卡片 2 出现了两次。</p>
<p>Lab 4 中你完成了发送端。现在，接收端要从两个文件中读取数据包，按顺序把它们连接起来，再使用相同的密钥还原消息。</p>
<div class="flow">
  <div class="flow-row">
    <div class="flow-box starter"><b>LAB 4 发送端</b><br>加密并打包</div>
    <span class="flow-arrow">-&gt;</span>
    <div class="flow-box">文本文件中的编号数据包</div>
    <span class="flow-arrow">-&gt;</span>
    <div class="flow-box starter"><b>LAB 5 接收端</b><br>合并并解密</div>
  </div>
</div>
<h3>接收端内部发生了什么</h3>
<p>两个样例输入 <code>fixtures/a.txt</code> 和 <code>fixtures/b.txt</code> 都以 <code>META 20 3</code> 开头。下表展示接收端会保留哪些 DATA 数据包。</p>
""" + table(
    ["", "Packet 0", "Packet 1", "Packet 2"],
    [
        ["<code>a.txt</code>", "<span class='tag'>DATA 0</span>", "", "<span class='tag'>DATA 2</span>"],
        ["<code>b.txt</code>", "", "<span class='tag'>DATA 1</span>", "<span class='tag'>DATA 2</span>"],
        ["<b>合并后</b>", "<span class='tag'>DATA 0</span>", "<span class='tag'>DATA 1</span>", "<span class='tag'>DATA 2</span><br><span class='fine'>只保留一份</span>"],
    ],
    "compact",
) + """
<p>加载时一共创建四个节点；合并时释放重复的 packet 2，保留三个节点。接收端使用 <code>KEY</code> 把 <code>Meet at the library.</code> 写入 <code>recovered.txt</code>，然后释放这三个节点。</p>
<p>你的工作包括链表操作、文件中标记的步骤，以及 <code>main</code> 的中间流程。起始代码会调用 Lab 4 提供的解析器和你完成的 <code>decrypt_bytes</code>。</p>
<p>整个实验分四个阶段：第 1 节和检查点 1 介绍基础；第 2 节准备练习 A，第 3 节准备练习 B；第 4 节和检查点 2 引出练习 C、D。每个阶段都应先测试，再继续下一阶段。</p>
"""


GUIDE_GOALS = """
<div class="callout blue-callout"><div class="callout-title">学习目标</div><div class="callout-body">
<ul class="bullets">
<li>定义节点，并完成链表的创建、遍历、查找、删除和链接反转。</li>
<li>修改调用者持有的头指针，并安全释放堆内存。</li>
<li>通过复用原节点合并两条有序链表。</li>
<li>在提供的 main 框架中把链表操作与文件辅助函数连接起来。</li>
</ul>
</div></div>
<h3>本地环境</h3>
<p>Lab 5 起始文件夹应与已完成的 Lab 4 文件夹放在同一目录。下图展示依赖关系与 Lab 5 的起点。</p>
<div class="two-col">
  <div class="card">
    <b class="navy">base_code/lab4/</b>
    <div class="fine" style="margin-top:2mm">
      <code>courier.h</code>：你完成的版本<br>
      <code>cipher.h</code>：已提供<br>
      <code>cipher.c</code>：你完成的版本<br>
      <code>support.c</code>：已提供<br>
      <code>support.h</code>：已提供
    </div>
  </div>
  <div class="card">
    <b class="navy">base_code/lab5/</b>
    <div class="fine" style="margin-top:2mm">
      <code>check_points/</code>：练习文件<br>
      <code>commands.txt</code>：编译与运行命令<br>
      <code>receiver.h</code>、<code>collect.c</code>、<code>merge.c</code><br>
      <code>receive.c</code>、<code>receiver_io.c</code>、<code>receiver_io.h</code>
    </div>
  </div>
</div>
<p>请从 VS Code 的 <code>commands.txt</code> 复制命令，<b>不要从 PDF 复制</b>，因为 PDF 自动换行可能破坏命令。所有程序都在 lab5 目录中一次构建、一次运行。macOS zsh 使用 <code>clang</code>，Windows MSYS2 UCRT64 Bash 使用 <code>gcc</code>。测试不需要键盘输入。</p>
<p>合并后的每个方框保存一个数据包，每个箭头指向下一个节点。第 1 节先用整数练习这些操作，第 2 节再把它们应用到数据包上。</p>
""" + callout(
    "接下来做什么",
    "<p>阅读后续章节，掌握完成实验所需的知识。你也可以随着练习进度只阅读相关部分，不必在开始前一次读完所有内容。</p>",
)


GUIDE_SECTION1 = """
<h1 class="first">1 练习基本操作<span class="rule"></span></h1>
<p>在这个整数链表中，每个节点保存一个值和一个 <code>next</code> 指针。<code>head</code> 保存第一个节点的地址，最后一个节点的 <code>next</code> 为 <code>NULL</code>，空链表的头指针也是 <code>NULL</code>。</p>
<div class="node-row" style="justify-content:center;margin:4mm 0 5mm">
  <b>head</b><span class="arrow">-&gt;</span><span class="node">10</span><span class="arrow">-&gt;</span><span class="node">20</span><span class="arrow">-&gt;</span><span class="node">30</span><span class="arrow">-&gt;</span><span class="node">NULL</span>
</div>
<p>方框里的数字用于标记节点，不代表节点地址；箭头表示如何到达下一个节点。检查点 1 使用这条整数链表，第 2 节再把同样的结构应用到数据包。</p>
<h2>1.1 遍历：访问每个节点</h2>
<p>使用临时指针从 <code>head</code> 开始，统计节点数量并求和。每到一个节点，先读取 <code>value</code>，更新计数和总和，然后沿 <code>next</code> 前进。在 C 中，<code>p-&gt;value</code> 读取值，<code>p = p-&gt;next</code> 让指针前进。读取之前必须确认当前指针不是 <code>NULL</code>。</p>
""" + table(
    ["访问后", "计数", "总和"],
    [["10", "1", "10"], ["20", "2", "30"], ["30", "3", "60"]],
    "compact",
) + """
<p>访问 30 后，指针变成 <code>NULL</code>，遍历停止。不要修改 <code>head</code>，这样链表之后还可以继续使用。</p>
<h2>1.2 查找：在第一个匹配处停止</h2>
<p>查找 20 时仍然从头遍历，但每一步都比较目标值。找到第一个匹配后立刻停止，并保留该节点地址。本例会经过 10，在 20 停止，不会继续到 30。若目标是 99，最终返回 <code>NULL</code>。查找不会修改链接，也不会分配内存。</p>
<h2>1.3 创建并追加：增加一个节点</h2>
<p>把 30 加到 <code>10 -&gt; 20</code> 末尾时，先调用 <code>malloc</code>。如果分配失败，链表保持不变；否则新节点保存 30，且 <code>next</code> 为 <code>NULL</code>。原来的尾节点 20 再指向新节点，于是得到 <code>10 -&gt; 20 -&gt; 30</code>。</p>
<p>如果链表为空，就让调用者的 <code>head</code> 接收新节点地址。连续追加时，可以用 tail 指针记录尾节点，检查点 1 就采用了这种方式。</p>
"""


GUIDE_SECTION1_CONT = """
<h2>1.4 删除：移除一个节点</h2>
<p>从 <code>10 -&gt; 20 -&gt; 30</code> 中删除 20，需要当前节点和它的前驱节点。让 10 的 <code>next</code> 指向 30 后，再释放节点 20，得到 <code>10 -&gt; 30</code>。只改链接而不调用 <code>free</code> 不会释放节点占用的内存。</p>
<p>如果要删除第一个节点，必须先让 <code>head</code> 指向第二个节点，再释放旧头节点。找不到目标时链表不变。节点释放后，绝不能再读取它的值或链接。</p>
<h2>1.5 释放：释放整条链表</h2>
<p><code>free(p)</code> 定义在 <code>stdlib.h</code> 中，用于释放 <code>p</code> 指向的节点。释放过程中，必须在调用 <code>free</code> 前先保存当前节点的 <code>next</code>，然后从保存下来的地址继续前进。结束时把 <code>head</code> 设为 <code>NULL</code>。</p>
<p>对于 <code>10 -&gt; 20 -&gt; 30</code>，先保存 20 的地址再释放 10，然后保存 30 的地址再释放 20。三次分配就需要三次 <code>free</code>；空链表不需要释放。</p>
<p><code>free</code> 不会清除其他指向同一块内存的指针。如果两个指针保存同一个地址，它们仍指向同一个节点；该节点只释放一次，此后不能通过其中任何一个指针访问它。</p>
<h2>1.6 反转链接</h2>
<p>要把 <code>10 -&gt; 20 -&gt; 30</code> 反转为 <code>30 -&gt; 20 -&gt; 10</code>，使用 previous、current 和 next 三个指针。开始时 <code>previous = NULL</code>，<code>current = head</code>。每一步先保存 <code>next</code>，再把 <code>current-&gt;next</code> 指向 previous，然后向前移动。</p>
<p>旧尾节点最终成为新的头节点。节点地址和值都不改变，也不分配或释放内存。空链表和单节点链表保持原样。接收端本身不需要反转，因为消息必须按递增 sequence 还原。</p>
<div class="checkpoint-title">检查点 1</div>
<p style="margin-top:2mm"><b>任务：</b>创建、遍历、查找、反转和删除。打开 <code>01_list_basics.c</code>，先用整数链表集中练习链接操作。节点需要一个整数 <code>value</code> 和一个 <code>next</code>。定义时链接必须使用结构体标签，因为此刻 typedef 名称还没有生效。完成 <code>main</code> 中的五个 TODO。</p>
<ol class="number-list">
<li>创建 <code>10 -&gt; 20 -&gt; 30</code>，每次分配都要检查；若分配失败，释放已有节点。</li>
<li>遍历时统计节点数和总和，预期为 3 和 60，且不修改 <code>head</code>。</li>
<li>按目标值查找头、中间、尾和不存在的节点；给定变量应保存第一个匹配节点或保持 <code>NULL</code>。</li>
<li>原地反转，再反转回来以恢复原顺序；测试还要包含空链表和单节点链表，地址和值不变。</li>
<li>删除时解除链接并释放每个目标的第一个匹配节点，同时保留其他节点。</li>
</ol>
<p>修改前先画链接图。TODO 应一次完成一步并运行一次，因为后面尚未完成的阶段可能导致失败。阶段消息会显示进度，最终应看到 <code>PASS Check Point 1</code>。</p>
"""


GUIDE_SECTION2 = """
<h1 class="first">2 从数据包到链接节点<span class="rule"></span></h1>
<h2>2.1 阅读结构图</h2>
<p>数据包节点使用相同的链接方式，只是原来的整数被替换为 Lab 4 的一个 <code>DataPacket</code>。指向下一个节点的链接与数据包本身分开保存。</p>
<div class="merge-diagram">
  <div class="node-row" style="justify-content:center">
    <b>head</b><span class="arrow">-&gt;</span>
    <div class="node" style="padding:2.5mm 4mm">packet<br><span class="fine">seq 0, length 8</span><br><b>next:</b> 下一个节点</div>
    <span class="arrow">-&gt;</span>
    <div class="node" style="padding:2.5mm 4mm">packet<br><span class="fine">seq 2, length 4</span><br><b>next:</b> NULL</div>
  </div>
</div>
<p><code>next</code> 保存下一个节点的地址，而不是 sequence 数值。header、payload 和 checksum 都完整保存在 <code>packet</code> 成员中。</p>
<h2>2.2 在头文件中定义节点</h2>
<p>练习 A1 要求在 <code>receiver.h</code> 中给出完整的 <code>PacketNode</code> 定义，结构体标签和 typedef 名称都使用 <code>PacketNode</code>。成员包括一个名为 <code>packet</code> 的 <code>DataPacket</code>，以及指向同一结构体类型的 <code>next</code> 指针。</p>
<p>对于节点指针 <code>p</code>，<code>p-&gt;packet.header.sequence</code> 读取 sequence，<code>p-&gt;next</code> 沿链接前进。<code>malloc(sizeof *p)</code> 分配一个完整节点所需的空间，使用前要检查结果是否为 <code>NULL</code>。结构体赋值会把整个数据包复制到节点中，而不会额外分配节点。</p>
<h2>2.3 函数什么时候需要修改 head？</h2>
<p>向空链表追加节点和释放整条链表都会改变调用者持有的 <code>head</code>，所以这两类函数的参数必须允许修改它。</p>
<p>例如，<code>free_packets(&amp;head)</code> 传入头变量的地址。函数通过“指向指针的指针”修改调用者真正的 <code>head</code>，最终把它设为 <code>NULL</code>。如果只传 <code>head</code>，函数拿到的只是第一个节点地址的副本；把副本清空不会影响调用者。</p>
<p>查找只读取链表，因此只需要第一个节点地址。根据这些需求和测试中的调用方式可以确定 A2-A4 的参数。A5 在 <code>receiver.h</code> 中添加匹配声明，函数定义仍放在 <code>collect.c</code>。</p>
""" + callout(
    "接下来做什么",
    "<p>练习 A 将节点定义、三个函数和头文件声明组合起来。应先让提供的测试通过，再进入第 3 节。</p>",
)


GUIDE_SECTION3 = """
<h1 class="first">3 合并两条有序链表<span class="rule"></span></h1>
<h2>3.1 目标是什么？</h2>
<p>两条数据包链表都已经按 sequence 排序。目标是把它们合并成一条严格递增的链表，每个 sequence 只保留一个节点。</p>
<p>左侧链表来自文件 A，右侧链表来自文件 B。<code>A:2</code> 和 <code>B:2</code> 是两个不同节点，但包含完全相同的数据包 2。合并时保留 <code>A:2</code>，释放 <code>B:2</code>。</p>
<h2>3.2 从开始到结束跟踪一个例子</h2>
<p>下面的方框代表实际节点，所以链接改变时，节点标签不会变化。“空”表示对应链表的头指针为 <code>NULL</code>。每条箭头指向下一个节点，每条链表最后都以空链接结束。</p>
<div class="merge-diagram">
  <div class="node-row"><b>开始：共四个节点</b><span class="node">A:0</span><span class="arrow">-&gt;</span><span class="node">A:2</span><span style="width:8mm"></span><span class="node">B:1</span><span class="arrow">-&gt;</span><span class="node">B:2</span><span style="width:8mm"></span><span class="node meta">结果：空</span></div>
  <div class="node-row"><b>1. 比较 0 和 1：取 A:0</b><span class="node">A:2</span><span style="width:8mm"></span><span class="node">B:1</span><span class="arrow">-&gt;</span><span class="node">B:2</span><span style="width:8mm"></span><span class="node meta">A:0</span></div>
  <div class="node-row"><b>2. 比较 2 和 1：取 B:1</b><span class="node">A:2</span><span style="width:8mm"></span><span class="node">B:2</span><span style="width:8mm"></span><span class="node meta">A:0</span><span class="arrow">-&gt;</span><span class="node meta">B:1</span></div>
  <div class="node-row"><b>3. 比较 2 和 2：保留 A:2，释放 B:2</b><span class="node meta">空</span><span style="width:8mm"></span><span class="node meta">空</span><span style="width:8mm"></span><span class="node meta">A:0</span><span class="arrow">-&gt;</span><span class="node meta">B:1</span><span class="arrow">-&gt;</span><span class="node meta">A:2</span></div>
</div>
<p>每次只需要比较两条输入当前最前面的节点。因为两条输入都有序，较小的首部就是下一位应进入结果的节点。sequence 相同时保留左侧节点。题目保证相同 sequence 的数据包内容一致，因此不需要比较 payload。</p>
"""


GUIDE_SECTION3_CONT = """
<h2>3.3 “移动节点”是什么意思？</h2>
<p>第一次移动后，左侧头从 <code>A:0</code> 改为 <code>A:2</code>，而 <code>A:0</code> 成为结果头。<code>A:0</code> 的 <code>next</code> 被设为 <code>NULL</code>，<code>A:2</code> 仍在原链表中。节点的地址和保存的数据包都不改变。</p>
<p>合并只改变头指针和 <code>next</code> 链接。每次移动都让剩余输入仍可访问，取下当前首节点并追加到结果。除了在 sequence 相同时释放一个重复节点，不分配或释放任何新节点。</p>
<h3>哪些指针描述结果链表？</h3>
<ul class="bullets">
<li><b>结果头指针</b>指向第一个保留节点。完成第 1 步后它指向 <code>A:0</code>，在本例中此后一直不变。</li>
<li><b>结果尾指针</b>指向最后一个保留节点。随着节点加入，它从 <code>A:0</code> 移到 <code>B:1</code>，再移到 <code>A:2</code>。</li>
</ul>
<p>第一次插入时，结果头和结果尾都指向被选中的节点。之后每加入一个节点，先让旧尾节点的 <code>next</code> 指向新节点，再更新尾指针。最后一条链接保持 <code>NULL</code>，尾指针指向一个实际存在的节点。</p>
<h2>3.4 合并什么时候结束？</h2>
<p>当一条输入先变为空时，另一条剩余链表可以按原顺序整体接到结果后面。例如左侧 <code>0 -&gt; 3</code>、右侧 <code>1</code>，先形成 <code>0 -&gt; 1</code>，再加入 3。两条输入都为空时，结果也为空。</p>
<p>结束时两个输入头都应为 <code>NULL</code>，所有保留节点都能从结果头访问。main 会先保存这条结果，再进行释放。</p>
<p><b>内存检查：</b>原来四个节点，释放 <code>B:2</code> 后剩下三个结果节点，main 保存完成后负责释放它们。维护结果尾指针可以避免反复扫描结果链表，每个输入节点只处理一次，因此时间复杂度是 O(n+m)。</p>
""" + callout(
    "接下来做什么",
    "<p>现在可以在 <code>merge.c</code> 中实现练习 B，并在头文件中加入函数声明。连接应用之前，应先测试链接是否正确。</p>",
)


GUIDE_SECTION4 = """
<h1 class="first">4 从两个文件恢复一条消息<span class="rule"></span></h1>
<h2>4.1 跟踪完整流程</h2>
<div class="flow">
  <div class="flow-row">
    <div class="flow-box">文件 A：0、2<br><b>链表 0 -&gt; 2</b></div>
    <span class="flow-arrow">-&gt;</span>
    <div class="flow-box starter">合并节点<br><b>0 -&gt; 1 -&gt; 2</b></div>
    <span class="flow-arrow">-&gt;</span>
    <div class="flow-box">用 KEY 解密并保存明文</div>
  </div>
  <div class="flow-row">
    <div class="flow-box">文件 B：1、2<br><b>链表 1 -&gt; 2</b></div>
  </div>
</div>
<p>对样例而言，这个流程会写出 20 字节的 <code>Meet at the library.</code>，末尾没有换行。写完后释放合并链表。</p>
<h2>4.2 文本文件怎样保存数据包？</h2>
<p>每个输入文件先有一行 META，然后有零行或多行 DATA。两个输入描述同一条消息，META 相互匹配。空消息的两个文件都只有 <code>META 0 0</code>。下面是 <code>fixtures/a.txt</code>：</p>
<pre>META 20 3
DATA 0 8 300478F9AC70F9AC 6E
DATA 2 4 8456916D DE</pre>
<ul class="bullets">
<li><code>META 20 3</code>：整条消息有 20 字节和 3 个数据包；它并不表示当前文件有三行 DATA。</li>
<li>每条 DATA 行保存一个数据包。最后一行中的 2 是 sequence，4 是有效 payload 长度，<code>8456916D</code> 表示四个加密字节 84 56 91 6D，<code>DE</code> 是校验和。</li>
</ul>
<h3>加载会构造什么？</h3>
<p>提供的解析器把 DATA 文本转换成 <code>DataPacket</code>，再由 <code>append_packet</code> 复制到新节点。META 不会变成节点。</p>
<div class="merge-diagram">
  <div class="node-row" style="justify-content:center">
    <b>head</b><span class="arrow">-&gt;</span>
    <div class="node" style="padding:2.5mm 4mm">packet: 0<br><span class="fine">8 字节</span><br><b>next:</b> 第二个节点地址</div>
    <span class="arrow">-&gt;</span>
    <div class="node" style="padding:2.5mm 4mm">packet: 2<br><span class="fine">4 字节</span><br><b>next:</b> NULL</div>
  </div>
</div>
<p>这些 <code>next</code> 指针只存在于内存中。文件 B 会形成 <code>1 -&gt; 2</code>。合并完成后，接收端按 sequence 顺序写出解密后的 payload。</p>
"""


GUIDE_SECTION4_IO = """
<h2>4.3 读取与写入文件</h2>
<p>练习 C 使用 <code>stdio.h</code> 中的四个操作。</p>
""" + table(
    ["操作", "需要检查的内容"],
    [
        ["<code>fopen</code>", "返回 <code>FILE *</code>；打开失败时返回 <code>NULL</code>。"],
        ["<code>fgets</code>", "把文本读入缓冲区，并保留读到的换行符。读取错误或尚未读到字符就遇到 EOF 时返回 <code>NULL</code>。"],
        ["<code>fwrite</code>", "写入指定数量的元素，返回实际写入的元素数。"],
        ["<code>fclose</code>", "关闭已经打开的文件流；返回 0 表示成功。"],
    ],
    "compact",
) + """
<p><b>选择模式：</b><code>"r"</code> 用于读取数据包文本，<code>"wb"</code> 用于创建或替换输出文件并写入精确的明文字节。<code>"a"</code> 会追加到旧内容，因此不适用。如果打开失败，就没有文件流可供读取、写入或关闭。</p>
<p><b>逐行读取：</b><code>fgets</code> 接收缓冲区、缓冲区容量和文件流。C1 读取 META 后，给定的 while 循环继续读取 DATA，直到 EOF 或出错；最后一行可能没有换行。每解析出一条 Record，就追加其中的数据包并记录状态。分配失败会停止继续读取。解析、循环条件和 <code>ferror</code> 已由起始代码写好。</p>
<p><b>写出精确字节数：</b>起始代码已经提供 <code>plain</code> 和字节数 <code>count</code>。<code>fwrite</code> 接收缓冲区、元素大小、元素数量和文件流。把每个元素设为一个字节并写入 <code>count</code> 个元素即可；返回值更小表示写入失败。输出中不需要字符串结束符，也不要额外添加换行。每个已打开的文件流都必须关闭一次，即使后面的读或写失败。</p>
<div class="checkpoint-title">检查点 2</div>
<p style="margin-top:2mm"><b>任务：</b>从文件中读取并显示一行。打开 <code>02_file_lifetime.c</code>；这个程序不需要键盘或命令行输入。它应打开 <code>fixtures/empty.txt</code>，把一行读入 128 字节缓冲区，原样打印，然后关闭文件。预期输出为 <code>META 0 0</code> 加一个换行。成功时返回 0；打开、读取或关闭失败时返回 1；每个打开过的文件都必须关闭。路径不存在时用于测试返回值 1。</p>
""" + callout(
    "接下来做什么",
    "<p>现在可以完成练习 C1-C2，并使用 commands.txt 运行 test_io。看到 <code>PASS Lab 5 Exercise C1-C2</code> 后即可开始练习 D。</p>",
)


GUIDE_SECTION4_MAIN = """
<h2>4.4 连接已经测试过的函数</h2>
<p>练习 D 要补全 <code>receive.c</code> 中 <code>main</code> 的中间流程：加载两条链表、合并、保存和释放。起始代码已经提供 <code>main</code> 参数、参数检查、最终状态输出和退出码；这些部分保持不变，只补全工作流 TODO。</p>
<h3>使用命令行参数</h3>
<p>例如命令 <code>./receive a.txt b.txt recovered.txt KEY</code> 的参数对应如下：</p>
""" + table(
    ["位置", "示例", "含义"],
    [
        ["0", "<code>./receive</code>", "可执行文件名"],
        ["1、2", "<code>a.txt</code>、<code>b.txt</code>", "两个输入路径"],
        ["3", "<code>recovered.txt</code>", "输出路径"],
        ["4", "<code>KEY</code>", "密钥文本"],
    ],
    "compact",
) + """
<p>文件函数接收路径；<code>argv[4]</code> 和 <code>strlen</code> 提供密钥及其字节数。起始代码会检查参数数量、空密钥和输出路径字符串是否与输入重复。</p>
<p><b>检查每个返回状态：</b>名为 <code>result</code> 的 <code>Result</code> 变量保存加载状态，之后也保存保存状态。只有 <code>RESULT_OK</code> 时才能继续；<code>RESULT_IO</code> 表示文件操作失败。提供的结尾代码会打印状态并决定成功或失败退出，因此不要再输出额外结果。</p>
<p><b>每条路径都要释放节点：</b>三个头指针一开始都是 <code>NULL</code>。两次加载都成功后才进行合并和保存；否则二者都跳过。随后无论成功还是失败，都释放三个链表。样例中四个已加载节点合并后释放一个重复节点，剩下三个；如果 B 无法打开，清理逻辑会释放 A 的节点，结尾报告 <code>RESULT IO</code>，同时跳过保存以保持已有输出不变。每个文件函数负责关闭自己的文件流。</p>
<p>输出文件应与两个输入文件分开。注意 <code>a.txt</code> 和 <code>./a.txt</code> 可能指向同一文件，而现有的字符串检查无法识别这种等价路径。</p>
""" + callout(
    "接下来做什么",
    "<p>练习 D 会把已经测试过的文件函数与链表函数连接起来。完成后的程序既能恢复样例消息，也能读取完成里程碑中的长消息。</p>",
)


def build_exercise_html() -> str:
    pages = [
        f"""
<section class="page">
  {cover_image("exercise")}
  <div class="cover-mask"></div>
  <div class="cover-tail-mask"></div>
  <div class="cover-text">
    <div class="cover-code">UESTCHN_1005</div>
    <div class="cover-title">程序设计导论</div>
    <div class="cover-rule"></div>
    <div class="cover-subtitle">Lab 5：秘密信使</div>
    <div class="cover-meta">2026-2027 第 1 学期<br>电子科技大学格拉斯哥海南学院</div>
  </div>
</section>
""",
        copyright_page("exercise"),
        contents_page(
            [
                ("练习 A：创建、查找与释放", 2),
                ("练习 B：合并链表", 4),
                ("练习 C：读取并保存文件", 6),
                ("练习 D：完成接收端", 8),
            ],
            "Lab 5 实验单",
        ),
        doc_page("Lab 5 实验单", 1, EXERCISE_EXERCISE_INTRO),
        doc_page("Lab 5 实验单", 2, EXERCISE_A),
        doc_page("Lab 5 实验单", 3, EXERCISE_A_CONT),
        doc_page("Lab 5 实验单", 4, EXERCISE_B),
        doc_page("Lab 5 实验单", 5, EXERCISE_B_TEST),
        doc_page("Lab 5 实验单", 6, EXERCISE_C),
        doc_page("Lab 5 实验单", 7, EXERCISE_C_TEST),
        doc_page("Lab 5 实验单", 8, EXERCISE_D),
        doc_page("Lab 5 实验单", 9, EXERCISE_D_CONT),
        doc_page("Lab 5 实验单", 10, EXERCISE_BUILD),
        doc_page("Lab 5 实验单", 11, EXERCISE_MILESTONE),
    ]
    return (
        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<title>Lab 5 实验单（中文）</title><style>"
        + CSS
        + "</style></head><body>"
        + "".join(pages)
        + "</body></html>"
    )


def build_guide_html() -> str:
    pages = [
        f"""
<section class="page">
  {cover_image("guide")}
  <div class="cover-mask"></div>
  <div class="cover-tail-mask"></div>
  <div class="cover-text">
    <div class="cover-code">UESTCHN_1005</div>
    <div class="cover-title">程序设计导论</div>
    <div class="cover-rule"></div>
    <div class="cover-subtitle">Lab 5：秘密信使</div>
    <div class="cover-meta">2026-2027 第 1 学期<br>电子科技大学格拉斯哥海南学院</div>
  </div>
</section>
""",
        copyright_page("guide"),
        contents_page(
            [
                ("Lab 5 学习指南", 1),
                ("简介", 1),
                ("1 练习基本操作", 3),
                ("2 从数据包到链接节点", 5),
                ("3 合并两条有序链表", 6),
                ("4 从两个文件恢复一条消息", 8),
            ],
            "Lab 5 学习指南",
        ),
        doc_page("Lab 5 学习指南", 1, GUIDE_INTRO),
        doc_page("Lab 5 学习指南", 2, GUIDE_GOALS),
        doc_page("Lab 5 学习指南", 3, GUIDE_SECTION1),
        doc_page("Lab 5 学习指南", 4, GUIDE_SECTION1_CONT),
        doc_page("Lab 5 学习指南", 5, GUIDE_SECTION2),
        doc_page("Lab 5 学习指南", 6, GUIDE_SECTION3),
        doc_page("Lab 5 学习指南", 7, GUIDE_SECTION3_CONT),
        doc_page("Lab 5 学习指南", 8, GUIDE_SECTION4),
        doc_page("Lab 5 学习指南", 9, GUIDE_SECTION4_IO),
        doc_page("Lab 5 学习指南", 10, GUIDE_SECTION4_MAIN),
    ]
    return (
        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<title>Lab 5 学习指南（中文）</title><style>"
        + CSS
        + "</style></head><body>"
        + "".join(pages)
        + "</body></html>"
    )


def render(html_path: Path, pdf_path: Path) -> None:
    uri = html_path.resolve().as_uri()
    subprocess.run(
        [
            str(EDGE),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--allow-file-access-from-files",
            f"--print-to-pdf={pdf_path}",
            uri,
        ],
        check=True,
        timeout=120,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    exercise_html = TMP / "exercise_cn.html"
    guide_html = TMP / "guide_cn.html"
    exercise_html.write_text(build_exercise_html(), encoding="utf-8")
    guide_html.write_text(build_guide_html(), encoding="utf-8")
    render(exercise_html, OUT / "Lab 5 实验单（中文）.pdf")
    render(guide_html, OUT / "Lab 5 学习指南（中文）.pdf")
    print(OUT / "Lab 5 实验单（中文）.pdf")
    print(OUT / "Lab 5 学习指南（中文）.pdf")


if __name__ == "__main__":
    main()
