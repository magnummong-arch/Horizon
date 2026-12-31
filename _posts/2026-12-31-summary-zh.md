---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: "zh"
---

{% raw %}
> 从 89 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [nv-uefi-unlocker：UEFI 阶段解锁 NVIDIA 显卡功能](#item-tech-news-1) ⭐️ 8.0/10
2. [40C3：终端指纹识别与转义序列泄露](#item-tech-news-2) ⭐️ 8.0/10
3. [美五机构推后量子迁移，NIST 设 2027 禁用期限](#item-tech-news-3) ⭐️ 8.0/10
4. [NIST 页面列出后量子密码迁移时间表](#item-tech-news-4) ⭐️ 7.0/10

**AI 创作者雷达**
1. [摩尔线程发布 S6000 等新品，宣称打通国产算力全链条](#item-ai-creator-1) ⭐️ 7.0/10
2. [英伟达提出 PhySpark：用三维轨迹给视频世界模型补物理监督](#item-ai-creator-2) ⭐️ 7.0/10

**财经新闻**
1. [美联储会议纪要：多数官员预计需进一步加息，部分对更大步幅持开放态度](#item-finance-news-1) ⭐️ 9.0/10
2. [市场监管总局发布外卖补贴规范十条，禁止平台强制商家骑手分担补贴成本](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [nv-uefi-unlocker：UEFI 阶段解锁 NVIDIA 显卡功能](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

GitHub 上的 Rust 项目 physicsdolphin/nv-uefi-unlocker 面向 Windows、Linux、Hackintosh 及其他可 EFI 启动系统，项目描述称可在 UEFI 预驱动阶段解锁 NVIDIA 显卡的 SS+、ReBAR 与 GPC/TPC 等功能。其流程依次为 SEC2 scrubber、FWSEC/WPR2、签名 Booter 和通用 PLM 攻击载荷 falcgen-payload，并称已在大多数 RTX 20/30/40 系列与 GTX 16 系列上验证。随附消息转述的社区实测称，RTX 4050 移动版核心数增加 20% 至 3072 个、RTX 4080 可解锁至 4080 Super 水平、RTX 4090 核心增至 16896 个。该工具通过修改临时寄存器唤醒被软屏蔽的计算单元，无需硬件改卡或刷写 VBIOS，断电即恢复原厂状态；但它不能绕过物理熔断，显存规格不变，并需调整安全启动设置。

github · physicsdolphin · 12月31日 03:30

**「背景」** 此前针对 NVIDIA GeForce 显卡的 UEFI 解锁工具主要因解除张量计算限速而受到关注：TechPowerUp 和 Tom's Hardware 的报道均提到，GeForce 的 FP16、BF16 与 TF32 张量运算在 FP32 累加下被限制为半速率，而相关工具可在启动阶段解除该限制。现在 nv-uefi-unlocker 的描述进一步覆盖 SS+、ReBAR 与 GPC/TPC，并扩展到 GTX 16 系列和多类 EFI 启动系统。

**「影响」** 由于解锁只在临时寄存器层面生效且不改变显存与熔断状态，期待长期获得更高核心数的用户不能把它当作稳定的硬件升级；他们需要在支持调整安全启动的 EFI 环境中运行该工具，并接受断电后回退。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.tomshardware.com/pc-components/gpus/open-source-usb-tool-unlocks-nvidias-half-speed-gpu-ai-limiter-on-windows-lifts-gpus-fp16-math-performance-up-to-65-percent-uefi-unlocker-covers-rtx-20-30-and-40-series-desktops-and-laptops">Open-source USB tool unlocks Nvidia&#x27;s half-speed GPU AI ...</a></li>
<li><a href="https://www.techpowerup.com/354316/new-uefi-tool-lifts-nvidias-tensor-cap-on-rtx-20-to-40-series-cards-in-windows">New UEFI Tool Lifts NVIDIA&#x27;s Tensor Cap on RTX 20 to 40 ...</a></li>

</ul>
</details>

**标签**: `#UEFI firmware`, `#NVIDIA GPU`, `#hardware modding`, `#Rust`, `#firmware security`

---

<a id="item-tech-news-2"></a>
### [40C3：终端指纹识别与转义序列泄露](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 8.0/10

在 40C3 的一场演讲中，演讲者考察了终端模拟器在接收数 KB 精心构造的转义序列时会泄露多少信息，面向关心终端隐私的用户和开发者。演讲聚焦终端指纹识别及信息泄露，覆盖利用终端自动应答识别终端软件的方法；社区讨论进一步补充了 Unicode 宽度测量和光标位置报告延迟等指纹技术。

hackernews · ryan-c · 12月30日 13:37 · [社区讨论](https://news.ycombinator.com/item?id=51118740)

**「背景」** 终端转义序列的安全问题由来已久：20 世纪 90 年代的 PK Safe ANSI 曾阻止键盘重映射攻击，HD Moore 在 2003 年的《Terminal Emulator Security Issues》论文中重点讨论了通过窗口标题应答实施命令注入。本次 40C3 演讲则把重点从代码执行转向信息泄露。

**「影响」** 能向终端写入转义序列的本地程序或远端会话，可能据此推断终端模拟器类型及其行为特征，因此在处理不可信输出或隐私敏感会话时，用户不能把终端仅当作被动显示层。对于依赖自动探测选择 256 色或 24 位色等能力的应用，这种探测也会带来隐私代价，需在兼容性与侵入性之间取舍。

**「社区讨论」** 有评论者报告，Unicode 宽度测量和光标位置报告（CPR）的自动应答延迟都可用于区分终端软件，并分享了自用的 ttyscan 与 blessed 工具；另一位评论者则认为靠脆弱启发式自动探测终端能力本身就是隐私侵犯，不如把输出展示给用户让其确认。讨论还提到，若终端程序知道用户所用字体，像 Durdraw 这样的 ASCII 艺术编辑器就能更准确地导出 PNG/GIF，并有人称赞演讲中提到的 Ghostty 文件系统泄露。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/event/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>

</ul>
</details>

**标签**: `#terminal emulators`, `#security`, `#fingerprinting`, `#privacy`, `#escape sequences`

---

<a id="item-tech-news-3"></a>
### [美五机构推后量子迁移，NIST 设 2027 禁用期限](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美国国家安全局等五家政府机构 12 月 30 日发布联合声明，呼吁加速向后量子密码迁移；NIST 同日更新指南，将小于 384 位的椭圆曲线算法列为现已弃用、2027 年 12 月 31 日后禁用。声明点名 DSA、已弃用的 Diffie-Hellman 组和配对密码为最脆弱、需立即缓解的类别，P-256、Ed25519 等椭圆曲线算法也在讨论之列。指南还称，RSA 等算法将在 2028 年底后弃用，并拟在 2032 年底后全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 后量子密码迁移旨在以能抵抗量子计算攻击的公钥算法，替换 RSA、Diffie-Hellman 和椭圆曲线等现行算法。Horizon 12 月 29 日日报曾报道，OpenSSH 10.7 已针对有限域和 256 位素数域椭圆曲线密码的不确定性作出初步响应；此次美国政府五机构的联合声明与 NIST 同日指南，则给出了具体的弃用和禁用时间表。

**「影响」** 对仍在使用 P-256、Ed25519 等短于 384 位椭圆曲线、DSA 或旧 Diffie-Hellman 组的系统与协议实现，2027 年 12 月 31 日是明确的禁用节点；依赖 RSA 的长期系统也需在 2028 年底弃用和 2032 年底拟全面禁用之前安排迁移，并优先处理被点名需立即缓解的三类算法。

**「社区讨论」** 评论中有人认为这次并非简单重复上一次公告，而是针对具体算法类别给出了更细的指引；也有人认为只是重申但语气更急迫，并注意到对 Diffie-Hellman 和配对密码的强调更强。还有评论者追问新规将如何影响 NIST 800-171/CMMC 2.0 中的 FIPS 加密要求，以及在签名算法被认为受影响的情况下比特币当日为何仍上涨近 4%。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">2026-12-29 — OpenSSH 10.7 ships large batch of fixes and early classical-crypto response</a></li>

</ul>
</details>

**标签**: `#post-quantum cryptography`, `#NIST`, `#cybersecurity policy`, `#elliptic curve cryptography`, `#cryptographic migration`

---

<a id="item-tech-news-4"></a>
### [NIST 页面列出后量子密码迁移时间表](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST 的密码算法过渡项目页列出了从 RSA 和椭圆曲线密码向后量子算法迁移的时间表。页面给出的节点包括：2028 年 12 月 31 日之后，RSA 以及使用 P-384 及以上曲线的椭圆曲线密码将被弃用。该内容面向仍依赖传统公钥密码的软件与安全工程团队，属于标准与迁移指引，而非已经交付的新密码实现。

hackernews · jacobedawson · 12月30日 22:47 · [社区讨论](https://news.ycombinator.com/item?id=51125724)

**「背景」** 此前，NIST IR 8547《向后量子密码标准过渡》的最终指南（外部资料称发布于 2026 年 10 月 27 日）提出在 2030 年后弃用量子脆弱公钥密码，并在 2035 年后于 NIST 标准与指南中禁止使用。当前的过渡项目页进一步列出具体算法节点，例如 2028 年底后弃用 RSA 与 P-384 及以上椭圆曲线密码。

**「影响」** 对仍使用 RSA 或 P-384 及以上椭圆曲线的系统，2028 年底是页面给出的弃用节点，团队需在此前完成算法盘点和依赖项评估，并规划向后量子算法迁移；有评论者指出，仅升级到更大曲线并不等同于完全后量子化。

**「社区讨论」** 评论中，有观点认为页面最实质的变化是把目标从“更大曲线”推进到完全后量子，另有人质疑 2028 年底的期限在快速变化的威胁面前过长，甚至认为两年后的时间表已难以及时应对。也有评论者猜测针对 256 位椭圆曲线的破解可能来自经典攻击、只是借迁移之机推动后量子算法，但这属于未经证实的推测。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://csrc.nist.gov/projects/crypto-transitions">Cryptographic Algorithm Transitions | CSRC</a></li>
<li><a href="https://www.myabt.com/blog/post-quantum-cryptography-financial-institutions">Post - Quantum Cryptography for Banks and Credit Unions</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#post-quantum cryptography`, `#NIST`, `#software security`, `#standards`

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [摩尔线程发布 S6000 等新品，宣称打通国产算力全链条](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247974299&amp;idx=1&amp;sn=ff7b8d7dd3cbdc2882dbbf8fb8609901) ⭐️ 7.0/10

2026 年 12 月 30 日，摩尔线程在 MUSA 开发者大会（MDC 2026）上发布新一代旗舰 GPU S6000、由 16 颗 S6000 集成的 SGX6000H 服务器、C256 超节点、夸娥（KUAE）3.0 十万卡级集群方案，以及 96GB 显存的 MTT S180 等 10 余款新品，并称 MUSA 开发者规模超过 100 万。官方宣称 S6000 的 AI 算力为上一代 S5000 的 3 倍、SGX6000H 同配置训练性能为 SGX5000 的 5 倍，C256 整机 AI 算力达 610 PFLOPS，KUAE 3.0 面向 10 万亿参数级模型训练。摩尔线程还称已联合数百家上下游伙伴打通从芯片设计、晶圆制造、封测到模组、整机和集群的“庐山”全链条国产化；京东则表示已用 S5000 建成万卡级集群，并计划明年建设十万卡集群。上述性能倍数、训练能力、全国产晶圆和稳定性等关键指标均来自厂商发布会说法，缺少第三方评测、价格和交付时间等可核实信息。

rss · 量子位 · 12月30日 08:33

**「为何此刻值得关注」** 这场发布会值得在当下关注，是因为摩尔线程把产品线从单卡扩展到超节点和十万卡集群，并判断 2027 年前沿模型竞争将需要 5 万亿至 10 万亿参数规模。已经发生的是产品与方案发布以及京东万卡集群的客户说法；十万卡集群仍属计划，性能与国产化程度尚未被独立验证。

**「内容切入角度」** 可做角度：把这场发布会整理成“已公布的产品与平台”和“待验证的厂商指标”两张清单，逐项核对 S6000、C256、KUAE 3.0 的对比基线、测试条件、价格、供货和交付时间，并说明“全链条国产化”具体覆盖哪些环节。

**标签**: `#国产GPU`, `#摩尔线程`, `#MUSA生态`, `#智算集群`, `#半导体国产化`

---

<a id="item-ai-creator-2"></a>
### [英伟达提出 PhySpark：用三维轨迹给视频世界模型补物理监督](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=3&amp;sn=5b38bd998cd96b80b7f1a36b55fbf227) ⭐️ 7.0/10

英伟达联合哈佛大学、UT Austin 和约翰斯·霍普金斯大学提出 PhySpark，一种面向视频世界模型的后训练方法：用 NVIDIA Isaac Sim/PhysX 生成带物理参数和三维轨迹的受控仿真事件，让视频预测与三维运动预测共享骨干网络，并施加轨迹、形状、能量和动量约束；标准推理仍只运行视频分支。论文/项目页报告，训练集包含 5,469 个事件、总时长 11.29 小时，覆盖 12 类物理机制和 28 种场景；在 Physics-IQ 固体力学子集上，Cosmos 3 Nano（16B）由预训练的 49.31 分、仅视频微调的 52.77 分升至 58.24 分，略高于预训练 Cosmos 3 Super（64B）的 57.74 分，2B 与 14B 骨干也高于各自仅视频微调的版本。基于 Nano 后训练模型训练的机器人策略，在 RoboTwin 2.0 七项仿真任务上的平均成功率从 81.6% 升至 89.9%。这些是论文与项目页报告的结果，评测限于固体力学子集和仿真环境，尚缺独立复现。

rss · 新智元 · 12月30日 06:19

**「为何值得关注」** 现在值得关注的是，它把“补物理”落到了可核查的训练设计上：受控仿真提供三维监督，三维分支只在训练时充当物理检查器。现有证据仍集中在刚体和固体力学，向更复杂物理现象与真实机器人环境的外推尚未证实。

**「内容角度」** 可做角度：围绕“16B 追平 64B”的适用边界做拆解——该对比只针对 Physics-IQ 固体力学子集，参照对象是预训练 64B 模型而非同规模微调版本；重点解释三维轨迹、形状与能量/动量约束如何回传为视频监督，以及机器人成功率提升目前仅是 RoboTwin 2.0 仿真结果。

**标签**: `#世界模型`, `#物理仿真`, `#后训练`, `#英伟达`, `#机器人策略`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储会议纪要：多数官员预计需进一步加息，部分对更大步幅持开放态度](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 9.0/10

美联储 12 月 8 日至 9 日会议纪要显示，几乎所有与会官员都判断，在其基准预期下，联邦基金利率目标区间可能还需进一步上调；少数官员认为，若通胀未能令人信服地向 2%目标回落，加息 50 个基点（通常一次为 25 个基点）也可能变得合适。该次会议一致决定加息 25 个基点，将利率区间提高至 4%-4.25%。

rss · CNBC Finance · 12月30日 19:43

**「背景」** 会议同时发布的利率预测（“点阵图”）指向 2027 年至少还会加息两次；官员们还将既不刺激也不抑制经济增长的“中性利率”整体预估上调至 3.4%，比 9 月的预测高 0.2 个百分点，比一年前高 0.4 个百分点，部分官员的理由是投资需求和生产率增长强劲。

**「影响」** 市场目前预计美联储在 1 月 26 日至 27 日的下次会议上再加息 25 个基点的概率较高，这意味着抵押贷款、信用卡等与政策利率挂钩的借贷成本可能进一步上升。

**标签**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#inflation`, `#FOMC`

---

<a id="item-finance-news-2"></a>
### [市场监管总局发布外卖补贴规范十条，禁止平台强制商家骑手分担补贴成本](https://content-static.cctvnews.cctv.com/snow-book/index.html?item_id=7818677859660477132&amp;amp;channelId=1215) ⭐️ 8.0/10

市场监管总局 12 月 30 日发布《外卖平台补贴行为规范十条》，明确平台不得强制或变相强制商家参加补贴活动，也不得要求商家、骑手承担补贴成本。平台开展补贴须至少提前 7 日公开补贴金额、类型和起止时间。

telegram · zaihuapd · 12月30日 12:53

**「背景」** 公告将平台通过红包、满减、价款减免、返现等方式降低实际交易价格的做法纳入“补贴”范围，并表示要遏制“拼补贴、拼价格、控流量”的非理性竞争。

<details><summary>参考链接</summary>
<ul>
<li><a href="http://www1.xinhuanet.com/fortune/20261230/6131723618c849df9c924a5dd217a821/c.html">市场监管总局关于发布外卖平台补贴行为规范十条的公告-新华网</a></li>

</ul>
</details>

**标签**: `#regulation`, `#platform economy`, `#food delivery`, `#fair competition`, `#China policy`

---
{% endraw %}
