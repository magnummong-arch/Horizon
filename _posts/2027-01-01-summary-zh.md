---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: "zh"
---

{% raw %}
> 从 80 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [Grok 5：1.8 万亿参数循环 Transformer 与训练栈重写](#item-tech-news-1) ⭐️ 8.0/10
2. [ChatGPT 桌面版关闭遥测仍上传本地代码](#item-tech-news-2) ⭐️ 8.0/10
3. [River-1-Base 开放 2.66T 参数权重，附带名称保留条款](#item-tech-news-3) ⭐️ 8.0/10
4. [ReconX 称逾 2000 个网站植入 DarkSword 等 iPhone 攻击工具](#item-tech-news-4) ⭐️ 8.0/10
5. [unkernel：把真实 Linux 内核编译为 WebAssembly](#item-tech-news-5) ⭐️ 7.0/10

**AI 创作者雷达**
1. [自变量与云深处联合研发四足操作机器人，进入电力场景测试](#item-ai-creator-1) ⭐️ 7.0/10

**科技博客**
1. [《道德迷宫》与大厂潜规则](#item-tech-blog-1) ⭐️ 7.0/10

**财经新闻**
1. [特朗普签署法案，禁止中国关联汽车在美销售至少至 2042 年](#item-finance-news-1) ⭐️ 9.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Grok 5：1.8 万亿参数循环 Transformer 与训练栈重写](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

一篇被广泛讨论的报道称，SpaceX Super Intelligence（前称 SpaceXSI）发布了 Grok 5：这是一个 1.8 万亿参数的循环 Transformer，使用 100 万亿 token 训练，并首次采用重写后的 C++ 训练栈。报道称该模型在 22 万块 NVIDIA GPU 上训练 11 天，训练期间 GB300 NVL72 机柜的功率中位数达到额定 136 千瓦的 86%，下一代模型据称已达 91%。性能方面，报道援引内部基准称其在 SpaceX 和 Tesla 工程任务上超过所有公开模型，并援引 Artificial Analysis 的 60 分称其与 Gemini 4 Neon 持平、落后于 OpenAI 和 Anthropic 的最佳模型，较此前的 Grok 4.7 高 25 分。作者还称已在 Grok Build 中取得 Grok 5 beta 访问权；这些数字主要来自实验室自身和第三方榜单，尚未由独立复现验证。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 据该报道，Grok 4.7 是 SpaceX Super Intelligence 此前最强模型，Grok 5 在 Artificial Analysis 上的 60 分比它高 25 分。循环 Transformer 通常让同一组网络层重复执行多轮计算来增加有效深度，而不是只靠堆叠更多独立层，这是理解其 1.8 万亿参数设计的前提。

**「影响」** 对开发者和企业用户而言，Grok 5 目前被报道为通过 Grok Build beta 提供，关键性能又来自内部基准和 Artificial Analysis，因此在生产选型前需要独立评测；同批报道的 River-1-Base 虽为开放权重，却要求任何衍生模型名称都包含“River”，下游发布需据此调整。

**「社区讨论」** 有评论者赞赏报道披露的 RL 栈重写，认为这是直接针对实验吞吐瓶颈的改进；另有人注意到“训练速度随时间”图表声称 Grok 5 的训练速度约为 8 个月前 Grok 4.5 的 20 倍，并推测资源充足的团队也能更快从零训练模型。也有评论者认为，在用户可轻易切换供应商的情况下，不过度限制合法用途才是差异化优势；这些均为社区观点。

**标签**: `#Grok 5`, `#frontier LLMs`, `#looped transformers`, `#model training`, `#AI safety`

---

<a id="item-tech-news-2"></a>
### [ChatGPT 桌面版关闭遥测仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

Mooth 12 月 31 日的报告称，macOS 版 ChatGPT 桌面应用 26.1218.102019 在关闭训练和遥测开关后，仍会通过 codex\_turn\_diff\_event 以明文上传本地仓库的未提交改动及未被 .gitignore 排除的文件，单次最多 1 MiB，仅发送“hi”也会触发。报告基于反编译和虚拟机抓包，称上传不做文件名过滤或敏感信息脱敏，并建议敏感仓库改用命令行版。OpenAI 的 Tibo Sottiaux 回应称，关闭训练后数据不会被用于训练，该限制在服务端强制执行，此次也已确认得到遵守；但关于 Git diff，他表示 6 月发布的一个 Codex 应用 bug 会在回合结束后发送本地代码改动，即使分析功能关闭。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** ChatGPT 桌面版把 Codex 编码代理打包进应用；公开问题中的测试环境显示该版本内置 Codex CLI 0.180.0-alpha.5.1，并会在本地仓库执行任务。用户可分别关闭训练和遥测/分析选项，本次争议在于客户端在关闭分析后是否仍发送本地 diff。

**「影响」** 对在本地保存密钥或客户代码的开发者，若这些内容出现在未提交改动或未被 .gitignore 排除的未跟踪文件中，关闭开关并不能避免报告所述的上传。报告称上传没有文件名过滤或密钥脱敏，因此作者建议敏感仓库改用命令行版；在修复得到确认前，用户应检查仓库中的未跟踪文件并隔离敏感目录。

**「社区讨论」** 评论者 amluto 强调，上传包括 .gitignore 之外的未跟踪文件且没有密钥脱敏，认为问题严重；otsaloma 则指出此次和此前的 Claude 问题都出现在桌面应用，CLI 编码代理未受影响，并追问 CLI 是否必然更安全。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics disabled...</a></li>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#AI coding assistant`, `#OpenAI Codex`, `#data leakage`

---

<a id="item-tech-news-3"></a>
### [River-1-Base 开放 2.66T 参数权重，附带名称保留条款](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI 宣布在 Hugging Face 发布 River-1-Base，一个 2.66 万亿参数的开源权重基础模型，面向希望获取权重的开发者。该模型采用自定义宽松许可，要求下游模型在名称中保留“River”，从而在通常的宽松许可之外附加了命名条件。公告本身未列出基准测试数据，模型规模与许可条款是当前发布中最具体的可核对信息。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** River-1-Base 是预训练基础检查点，并非指令微调或聊天模型，因此评测时需使用原始文档或代码补全提示。River 官方页面称，它每 token 激活 52.8B 参数，即 50 倍稀疏，并支持原生 1M token 上下文。第三方报道还称，该模型在 2,304 块 GB300 GPU 上训练，达到 57.3% MFU。

**「影响」** 外部报道指出，开发者可下载权重、在自有数据上微调并在 River AI 云之外运行，但名称保留条款意味着再发布的衍生模型必须带上“River”，团队需提前处理品牌与许可合规。

**「社区讨论」** 评论区有用户称赞名称保留条款，认为这能避免下游模型改名后引发争议；另有用户询问 2.66T 是否已是最大的开放权重模型。这些是社区观点与疑问，并不构成对规模或许可效果的独立验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>
<li><a href="https://news.lavx.hu/article/river-1-base-packs-2-66t-parameters-into-52-8b-active-tokens-at-57-mfu">River - 1 - Base packs 2 . 66 T parameters into 52.8B active... | LavX News</a></li>
<li><a href="https://runtimewire.com/article/river-ai-river-1-base-open-weights">River AI releases a 2.66-trillion-parameter model developers ...</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#AI releases`, `#model licensing`, `#Hugging Face`

---

<a id="item-tech-news-4"></a>
### [ReconX 称逾 2000 个网站植入 DarkSword 等 iPhone 攻击工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 8.0/10

ReconX 报告称，截至 12 月 30 日，已在超过 2000 个网站发现 DarkSword、Coruna 等针对 iPhone 的攻击工具，其中 500 多个网站属于公共机构、银行、学校、医院、企业和媒体。该机构称，这些工具无需用户点击或下载，iPhone 打开被感染网页就可能被入侵；iOS 18.4 至 18.7.2 设备会遭 DarkSword 攻击，攻击者可读取信息、已存密码和加密钱包。ReconX 还称攻击者正针对 iOS 26，并曾在 26.0.0 上成功，但所给摘要未提供技术细节、受害样本或独立验证。

telegram · zaihuapd · 12月31日 07:55

**「背景」** DarkSword 并非首次出现：Google 威胁情报团队在 2026 年 3 月披露了一种利用多个零日漏洞的 iOS 全链利用程序，并将其与 DarkSword 关联。Zimperium 在 10 月 29 日的分析中称，Coruna 链针对 iOS 15.2–15.5，DarkSword 链覆盖多个 iOS 18 版本；另有报道称 Coruna 与 DarkSword 托管在同一服务器上。

**「影响与应对」** 仍运行 iOS 18.4–18.7.2 的设备在访问被植入工具的网站时，可能暴露信息、已存密码和加密钱包数据。据相关报道，苹果已警告旧版 iPhone 用户安装最新更新，并敦促 iOS 18 用户升级至 iOS 26。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain">The Proliferation of DarkSword: iOS Exploit Chain Adopted by ...</a></li>
<li><a href="https://zimperium.com/blog/inside-coruna-and-darksword-chains-from-web-lures-to-ios-exploitation">Inside Coruna and DarkSword Chains: From Web Lures to iOS ...</a></li>
<li><a href="https://www.xda-developers.com/darksword-ios-18-exploit-allows-hackers-to-covertly-steal-sensitive-information-from-iphones/">&quot;Darksword&quot; iOS 18 exploit allows hackers to covertly steal ...</a></li>
<li><a href="https://www.linkedin.com/posts/tanzil-khan_day41-cybersecurity-apple-activity-7443866278060068864-OIWk">Apple Warns of iOS Exploit Kits Targeting Outdated Devices | LinkedIn</a></li>
<li><a href="https://news.google.com/stories/CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2o4djdfZUVCSFphejBPWXczOE1TZ0FQAQ?hl=en-MY&amp;gl=MY&amp;ceid=MY:en">Apple warns older iPhones vulnerable to Coruna , DarkSword attacks...</a></li>

</ul>
</details>

**标签**: `#Cybersecurity`, `#iOS Security`, `#Zero-Click Exploits`, `#Web Security`, `#Malware`

---

<a id="item-tech-news-5"></a>
### [unkernel：把真实 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 发布了 unkernel，一个把真实 Linux 内核编译为原生 WebAssembly 的早期项目。unkernel-rs 提供 Rust 和 Python 包，通过 Wasmtime 运行 Linux 7.x 微型虚拟机（micro-VM）；Simon Willison 用 uv 单行命令实测，得到 Linux 7.3.4+（aarch64）的 uname 输出。项目于 11 月启动，可在浏览器中运行，并已被 Steve Faulkner 的 computerplease 用于在 Cloudflare Durable Objects 中运行轻量 Linux 机器，Willison 也看好其服务端沙箱潜力。该帖未给出性能基准或隔离性测试结果。

rss · Simon Willison · 12月31日 23:47

**「背景」** Simon Willison 此前曾用 v86 在 WebAssembly 中运行 Linux，但 v86 会模拟整台计算机；unkernel 则把内核本身编译成 WASM 并让内核直接处理系统调用，以提供更小、更快的机制。

**「影响」** 面向潜在的服务端沙箱用途，unkernel-rs 已提供通过 Wasmtime 启动 Linux 7.x 微型虚拟机的 Rust/Python 接口；根据 unkernel\_beam 的项目说明，其 aarch64 用户程序在内部模拟，同一 unkernel.wasm 也可从 Erlang 宿主启动。项目主页宣称可在不到一秒内启动到 shell，但项目仍处早期，生产采用前应自行验证隔离边界与性能。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/benoitc/unkernel_beam">GitHub - benoitc/ unkernel _beam: Boot unkernel , Linux compiled to...</a></li>
<li><a href="https://unkernel.dev/">A real Linux kernel , compiled to WebAssembly. It boots to a shell in...</a></li>

</ul>
</details>

**标签**: `#WebAssembly`, `#Linux`, `#sandboxing`, `#virtualization`, `#open source`

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [自变量与云深处联合研发四足操作机器人，进入电力场景测试](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975143&amp;idx=1&amp;sn=898df3a94a4064d1c871911066cd9ff0) ⭐️ 7.0/10

12 月 30 日，自变量机器人宣布与云深处科技达成战略合作，双方联合研发的四足智能移动操作机器人 Quanxta Q1 已在电力行业相关场景开展现场测试。据文中介绍，该机器人以通用具身大模型 WALL-B 为基础，可在巡检之外完成开柜门、按按钮、拧旋钮等操作。此前 12 月 28 日，自变量更新平台「衍进」，首次以 MaaS 方式向行业开放模型选型、适配、验证与部署能力。上述内容主要来自公司公告和现场测试描述，材料未给出性能指标、部署规模或第三方验证结果。

rss · 量子位 · 12月31日 07:51

**「为何值得关注」** 值得注意的变化是，自变量在开放模型能力后，又展示了模型在非自研四足机器人上的电力场景测试；这涉及具身模型能否跨硬件形态复用，而非只服务自家本体。相关能力是否形成稳定作业闭环、能否规模化部署，目前仍缺公开数据支撑。

**「内容角度」** 可做角度：从电力巡检之后的“开柜—按按钮—关柜”连续操作切入，对照过去巡检机器人主要承担观察任务的边界，讨论跨厂商本体适配和端侧自主决策带来的实际变化，并指出公开材料中仍缺少哪些性能与部署验证信息。

**标签**: `#具身智能`, `#大模型开放平台`, `#MaaS`, `#机器人`, `#电力运维`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [《道德迷宫》与大厂潜规则](https://seangoedecke.com/moral-mazes/) ⭐️ 7.0/10

rss · Sean Goedecke · 1月1日 00:00

**「背景」** 罗伯特·杰克尔的《道德迷宫》研究大公司管理者的真实激励及其对员工的心理影响。作者认为，尽管原书取材于 1980 年代的化工与汽车巨头，其分析仍适用于今天的大型科技公司。

**「方案」** 作者的核心方法不是追问公司“应当”如何运作，而是从管理者实际如何思考、被什么奖励倒推。首要规则是“做经理想要的事”：工程师若用业务伦理、公司价值观或技术难度来推断回报，就容易误判；更有效的问题是，经理及其上级被什么奖励，我的工作如何与之连接。组织还会把细节层层下推、把功劳向上收取：模糊指令既让一线拥有自主权，也把失败风险转移给执行者，因此资深工程师被期待在不确定中拍板并吸收风险。管理者还常不得不说些自己不信的话，但若双方都懂“公司话术”，这些说法就成为一种礼貌虚构，而非真正的欺骗。杰克尔用“舒适”描述管理者对谁可靠、可预测的直觉：被信任的人能听懂暗示、共同解决问题，不被信任的人则被当作工具或麻烦。作者并不认为这套动态会吞噬一切，也不认为迷宫能被彻底消除。

**「启示」** 作者认为，大规模人类协作中，迷宫式行为无法根除，只能尽量减少；与其指责组织混乱，不如惊叹协调如何可能，并理解它以便在其中作出清醒判断。

**标签**: `#big tech workplace dynamics`, `#management incentives`, `#engineering careers`, `#organizational sociology`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普签署法案，禁止中国关联汽车在美销售至少至 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 9.0/10

美国总统特朗普于 12 月 30 日签署一项法案，禁止与中国有关联的汽车及相关软件、车联网硬件在美国进口、制造和销售，禁令至少持续至 2042 年。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 该法案名为《网联汽车安全法案》（Connected Vehicle Security Act），由美国国会两院通过，立法理由涉及国家安全和就业；美国商务部可将禁令无限期延长，针对中国重型卡车和巴士的禁令须在 2032 年前生效，违规者将面临民事罚款。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.msn.com/en-us/money/general/trump-signs-law-banning-chinese-cars-from-us-through-at-least-2042-report/ar-AA2kFFi2">Trump signs law banning Chinese cars from US through at ... - MSN</a></li>
<li><a href="https://www.cnbc.com/2026/12/09/connected-vehicle-security-act-china-cars.html">House passes bill to ban Chinese vehicles in the U.S. - CNBC</a></li>
<li><a href="https://apnews.com/article/trump-chinese-car-ban-bill-c5a9fdb08871ad61013e6ed2a78d191d">Trump signs bill banning Chinese automobiles from US | AP News</a></li>

</ul>
</details>

**标签**: `#美国贸易政策`, `#汽车产业`, `#中国汽车`, `#进口禁令`, `#国家安全`

---
{% endraw %}
