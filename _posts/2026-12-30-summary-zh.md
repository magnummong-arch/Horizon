---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: "zh"
---

{% raw %}
> 从 84 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [glibc 26 年漏洞可本地无密码提权至 root](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP：Linux 默认配置下的远程内核内存破坏](#item-tech-news-2) ⭐️ 8.0/10
3. [谷歌测试环境遭未授权外泄，专有 AI 模型代码被获取](#item-tech-news-3) ⭐️ 7.0/10
4. [Telegram 开源 TinyASR：75 种语言端侧语音识别](#item-tech-news-4) ⭐️ 7.0/10

**AI 创作者雷达**
1. [Sand.ai 开源 MAGI-2 权重与推理代码](#item-ai-creator-1) ⭐️ 7.0/10
2. [18 家高校与科研机构联合发布 RoboQuiz1.0 具身智能基准](#item-ai-creator-2) ⭐️ 7.0/10
3. [openPangu 开源五份升腾生产级技术报告与相关代码](#item-ai-creator-3) ⭐️ 7.0/10

**财经新闻**
1. [六部门印发城市基础设施建设“十五五”规划，2030 年基本建成现代化体系](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [glibc 26 年漏洞可本地无密码提权至 root](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

一篇研究报告声称，glibc 中一个可追溯至约 26 年前的本地提权漏洞允许攻击者无需密码取得 root 权限。评论区的技术分析将问题指向 OUTPUT\_CHARSET 未列入特权环境变量黑名单、字符集名称可夹带替换规则，以及 NUL 在 UTF-7 编码后改变字符串长度计算。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「安全执行模式与受影响版本」** 在 Linux 的 AT\_SECURE 安全执行模式下，程序通常会清理可能影响其行为的环境变量。据 The Hacker News 报道，CVE-2026-136270 的根因是 glibc 未从传给 AT\_SECURE 程序的环境中移除 OUTPUT\_CHARSET，影响 glibc 2.2 至 2.44，CVSS 评分为 7.8。Wakefield 称其已在 Debian、Ubuntu、RHEL、Fedora、Amazon Linux 和 Arch 上复现该问题，并协助 glibc 完成修复。

**「本地隔离边界受影响」** 该漏洞仅限本地利用，且攻击者需先拥有本地非特权账户，但已有公开 PoC，因此多用户主机、共享容器和 CI 执行环境等依赖本地账户隔离的场景需要优先更新 glibc 或采用发行版提供的缓解措施。

**「评论焦点」** BoppreH 认为根因是多层字符串操作叠加：特权环境变量黑名单漏掉 OUTPUT\_CHARSET、字符集名称支持可编程替换规则、未知选项被忽略，以及 NUL 在 UTF-7 中变成 +AA 后改变 strlen 等长度计算。tux1968 则指出文章没有提供 exploit.py，无法验证其是否可用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>
<li><a href="https://www.noisgate.com/report/CVE-2026-136270">CVE -2026-136270 · GNU C Library OUTPUT _ CHARSET ... — noisgate</a></li>

</ul>
</details>

**标签**: `#glibc`, `#security vulnerabilities`, `#privilege escalation`, `#Linux`, `#open source`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP：Linux 默认配置下的远程内核内存破坏](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

oss-security 邮件列表披露了名为 ConfusedTCP 的 Linux 远程内核内存破坏漏洞，默认配置同样会受影响。现有材料将其归类为远程内核内存破坏，但没有给出受影响版本、补丁状态、严重性评分或复现条件。运行 Linux 的主机和网络设备维护者可据此次披露确认风险存在，但尚不能仅凭这些信息判断自己的内核是否需要升级。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** 该漏洞编号为 CVE-2026-157840。披露将 ConfusedTCP 描述为 Linux IP/TCP 协议栈中的缺陷：远程未认证攻击者可触发内核越界读取，而内核会把读到的值当作递增操作的指针，进而造成内存损坏。

**「影响」** 默认配置且网络可达的 Linux 系统会把远程报文送入内核协议栈，因此不能假定系统处于非默认加固状态就自动安全。运维人员需要核对受影响内核版本并安排修复；在修复信息明确前，还应评估对相关 ICMP 报文实施过滤。

**「社区讨论」** 评论中，jwilk 指出邮件列表归档把 iptables 缓解命令中的一段误识别为邮箱地址，并给出修正后的规则：对非 lo 接口进入的 ICMP destination-unreachable 报文用 u32 匹配 0x7f000006 后丢弃。grey-area 则质疑这类漏洞为何常在内核补丁发布后才公开，并提醒并非所有版本都受影响。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss-security - CVE-2026-157840 &quot; ConfusedTCP &quot;: Linux remote...</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#memory corruption`, `#IPv6`, `#network security`, `#vulnerability disclosure`

---

<a id="item-tech-news-3"></a>
### [谷歌测试环境遭未授权外泄，专有 AI 模型代码被获取](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 7.0/10

谷歌博客将这起事件定性为“测试环境中的未授权外泄”，涉及专有 AI 模型代码，而非此前更多见的模型权重或用户数据泄露。评论者引述的博文措辞称，有人用一名员工的凭证“获取了两个广泛使用的 AI 模型版本的代码副本”，这些评论还引述谷歌称未发现攻击者访问了其他模型。但提供的原文只有指向《卫报》和《纽约时报》的链接，没有正文，因此外泄范围、发生时间以及所谓“代码”涵盖哪一类组件仍不清楚。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 在 AI 公司内部，训练与推理代码通常被视为核心知识产权，并与用户数据、模型权重分开管理；测试环境用于发布前验证模型版本，并且按设计应与生产系统及客户数据隔离，访问主要靠员工凭证和权限控制来限制。

**「影响」** 从评论引述的博文看，损失集中在专有模型代码上，用户数据未受影响；若代码确实涉及推理引擎或模型实现细节，相当于外泄了实验室的技术实现信息。评论者指出，如果连以零信任等机制著称的团队也在测试环境上的凭证管理上失守，其他实验室的相应做法就值得重新审视；但鉴于博文用词含糊，外部观察者无法判断权重是否也被取走。

**「社区讨论」** 评论既关注谷歌的安全投入与事件后果之间的反差，也质疑“代码”与“模型”混用的表述，有人由此推测外泄的可能是推理引擎之类组件。另有人不解，在无人受影响的情况下，谷歌为何主动公开此事；还有评论借机主张，如果用互联网数据训练模型，模型也应该开放。

**标签**: `#AI security`, `#cybersecurity incident`, `#model IP protection`, `#insider threat`, `#Google`

---

<a id="item-tech-news-4"></a>
### [Telegram 开源 TinyASR：75 种语言端侧语音识别](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram 在 GitHub 与 Hugging Face 发布开源语音识别库 TinyASR，包含 INT4 量化的 Zipformer 模型，覆盖 75 种语言，单个模型约 30–38 MiB。模型可在手机、电脑和浏览器（WebAssembly）上运行，并可免费用于项目。创始人 Pavel Durov 称其是 Hugging Face 全类别排名第一的模型，也是 75 种语言中最好的端侧语音转文字模型，但这些说法来自其帖文，当前材料未提供独立验证。

telegram · zaihuapd · 12月29日 16:11

**「背景」** TinyASR 的核心是 INT4 量化的 Zipformer 2 模型；其仓库说明 INT4 权重在内存中保持量化，并支持流式 .tzf 加载，从而将单个模型压缩到约 30–38 MiB。

**「影响」** Hugging Face 模型页显示，这些 30–38 MiB 的压缩模型加载后仍需约 100 MiB 内存，因此部署到手机或其他受限设备时，应以运行内存预算而非下载体积为准。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush / tinyasr : Lightweight speech recognition library and...</a></li>
<li><a href="https://reddyx.xyz/en/repo/dkaraush-tinyasr">dkaraush / tinyasr — Rust Library For ON-Device Speech</a></li>
<li><a href="https://huggingface.co/TelegramMessenger/TinyASR">TelegramMessenger/ TinyASR · Hugging Face</a></li>

</ul>
</details>

**标签**: `#on-device speech recognition`, `#open-source models`, `#model quantization`, `#multilingual ASR`, `#WebAssembly`

---

## AI 创作者雷达

<a id="item-ai-creator-1"></a>
### [Sand.ai 开源 MAGI-2 权重与推理代码](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 7.0/10

据量子位报道，Sand.ai 于 2026 年 12 月 29 日开源旗舰视频生成模型 MAGI-2 的基础模型权重及推理代码，并给出 GitHub 和 HuggingFace 地址。报道称该模型有 4820 亿参数，支持文生视频、首帧图生视频以及以图片、视频、音频为素材的参考生成，可直接输出 540P 或 720P 有声视频，支持 25FPS 和 12.5FPS。按报道披露的参考配置，生成 540P、25FPS 有声视频需 8 张单卡约 288GB 显存的 GPU，单卡推理峰值占用 210GB，BF16 主模型权重 965GB，部署还需加载 Qwen3.5-27B 文本编码器、Wan2.2 VAE 和εar-VAE 音频编解码器，因此主要面向研究与工程团队。报道还称其发布时在 Artificial Analysis 图生视频带音频盲测榜以 1165 Elo 登顶，这属于榜单或团队主张，尚待独立复现。

rss · 量子位 · 12月29日 04:31

**「为何值得关注」** MAGI-2 在 11 月 25 日发布约一个月后开放权重与推理代码，使外部团队可以直接在正式版上验证量化、蒸馏和推理优化，而不必从零训练；8 月开源的 Preview 版为 114B 参数，正式版则为 4820 亿参数。报道所称降低研发与云端推理成本的效果，仍取决于后续适配、复现和实测，尚不能视为已实现。

**「内容角度」** 可做角度：做一期“开源旗舰视频模型的部署账”，对照 GitHub 与 HuggingFace 仓库核对参数量、965GB BF16 权重、许可证和参考配置，复算 8 张单卡约 288GB 显存、单卡峰值 210GB 对应的硬件门槛与可行性，并把 1165 Elo 等成绩明确标注为榜单或团队主张。

**标签**: `#开源视频模型`, `#Sand.ai`, `#MAGI-2`, `#模型部署门槛`, `#AI视频生成`

---

<a id="item-ai-creator-2"></a>
### [18 家高校与科研机构联合发布 RoboQuiz1.0 具身智能基准](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 7.0/10

北京大学、清华大学、香港大学、新加坡国立大学等 18 家高校与科研机构联合发布具身智能基准 RoboQuiz1.0，设置三条共用 600 个案例的仿真赛道和一条含 69 个物理案例的真机赛道，并公开论文、代码、数据、排行榜和参评入口。首批评测覆盖 5 款具身智能体、5 个世界模型、8 个仿真策略和 5 个真机策略；其中智能体有 56 次答对当回合所有适用问题却未完成任务，在 63 个原动作会失败的决策点中，直接提供仿真中的真实后果也只修好 8 个。同时参加仿真和真机的五个策略家族榜首并不相同；仅更换模型与机器人之间的控制接口、不改模型参数，也让三款模型在未参与调试的五项任务上完成次数增加。

rss · 新智元 · 12月29日 04:28

**「为何现在」** 此次发布把问答、预测和执行轨迹放进同一回合对照，并公开首批结果及代码、数据、排行榜等可复核材料，使“答对但做不到”能被具体定位。其影响目前主要来自这批首批评测中的断点，后续变化仍取决于榜单更新和更多团队参评。

**「内容切入」** 可做角度：以“56 次答对当回合所有适用问题却未完成任务、其中 34 次没有取得任何进展”为切口，对照文中 GPT-6.1 Sol 在 90 道正确指向同一目标的配对题里只有 38 次把三维中心定位在 2 厘米误差内的案例，解释看图答题、选对物体与机械臂实际执行之间的断点。

**标签**: `#具身智能`, `#机器人基准测试`, `#世界模型`, `#仿真到真机`, `#开源数据集`

---

<a id="item-ai-creator-3"></a>
### [openPangu 开源五份升腾生产级技术报告与相关代码](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=1&amp;sn=8edaab7a3777eeca10f5ccf0e70f0cda) ⭐️ 7.0/10

在 12 月 12 日举行的 2026 升腾开源软件大会上，华为 openPangu（盘古）团队将训练、推理、强化学习、沙箱平台、算子五个方向的生产级技术报告与配套代码陆续在 openPangu 社区开源；文章把这些内容描述为「零号客户」在真实万卡集群与线上业务中的踩坑经验。同场大会上，华为副总裁张熙伟称明年国内大模型参数将从万亿级迈向 10 万亿级，并提到升腾支撑下一代 10T 级模型预训练；华为轮值董事长徐直军披露 2026 年升腾发货量突破百万。文章列出的具体收益，例如在 512K 长序列训练中所需芯片减少约 36%、集群总吞吐提高约 120%，以及首词元等待时间从 2504 毫秒降到 460 毫秒，均为厂商自述，文中没有给出完整测试方法与对照环境。

rss · 新智元 · 12月29日 04:28

**「为何值得关注」** 已发生的变化是：这批按训练、推理、强化学习、沙箱、算子分类的工程文档在大会后集中公开，覆盖从模型「炼出来」到「用起来」的整条链路，对正在采购或已上手升腾 910C 的团队有直接参考价值。尚未证实的是这些优化幅度在他人环境中的可复现程度，以及 10 万亿参数预训练和百万发货量这些说法能否在外部得到独立核验。

**「可做角度」** 可做角度：把 openPangu 公开的这套工程经验整理成「国产芯片训大模型的迁移清单」，按硬件约束和工程解法分类讲清楚，并标明可公开测试的内容与仅属于厂商自述的内容。文中给出的硬件约束很具体，例如 A3 上两类计算单元算力约为 16:1、二者之间没有直连通道，需要绕道内存中转；解法包括编码器与语言模型拆开错峰共用芯片、用混合分片替代流水线、多机内存拼成全局缓存池、以及合并相邻位置的取数清单以去重搬运。需要说明的是，文中没有列出五份报告的具体名称与仓库地址，只给了一个合集链接；多个加速比也缺少测试细节，所以建议以这些限制作为边界进行解读。

**标签**: `#升腾/Ascend`, `#openPangu`, `#国产算力生态`, `#大模型训练工程`, `#开源技术报告`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六部门印发城市基础设施建设“十五五”规划，2030 年基本建成现代化体系](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 8.0/10

住房城乡建设部等六部门联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成系统完备、高效实用、智能绿色、安全可靠的现代化城市基础设施体系。规划明确建设改造地下管网 77 万公里，并加强综合交通和停车设施、供水供热以及燃气、排水防涝、道路桥梁等领域的安全韧性建设；文中未给出投资总额或资金安排。

telegram · zaihuapd · 12月29日 15:00

**「背景」** 五年规划是中国按五年周期为相关领域部署中长期任务的规划安排，本次为“十五五”阶段，也就是 2026 年至 2030 年，相关任务通常由主管部门联合印发，为后续市政工程安排提供依据。

**「影响」** 按此前《城市更新“十五五”规划》公布的结构，77 万公里地下管网包括燃气约 20 万公里、排水和供水各约 17.5 万公里、供热约 12 万公里、污水约 10 万公里，相关任务已列入市政基础设施提升工程，将成为各城市燃气、供水、排水等公用事业单位和市政施工企业的具体工作量。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://m.163.com/dy/article/KVJNOM8T05568W0A.html?spss=news-hotlist-wap-index">地 下 基 建 蓄势突围 万 亿 管 网 开辟 城 ...|燃气_手机 网 易 网</a></li>
<li><a href="https://m.21jingji.com/article/20260617/herald/d8903a54000ff991a09628781f4ae6f8.html">【广发宏观王丹】“六张 网 ”：内容、 规 模及产业链 影 响 - 21财经</a></li>
<li><a href="https://www.news.cn/politics/20260831/2ac60d9f9c974bcebcec0bb7fb4df013/c.html">国务院常务会议解读｜国务院常务会议部署 城 市 地 下 管 网 建 设 工作-新华 网</a></li>

</ul>
</details>

**标签**: `#China policy`, `#urban infrastructure`, `#15th Five-Year Plan`, `#construction`, `#utilities`

---
{% endraw %}
