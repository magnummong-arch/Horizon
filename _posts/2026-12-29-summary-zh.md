---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: "zh"
---

{% raw %}
> 从 77 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [Ansible Galaxy 官方仓库被报遭重大入侵](#item-tech-news-1) ⭐️ 8.0/10
2. [OpenSSH 10.7 发布：大量安全修复并首度回应经典密码学不确定性](#item-tech-news-2) ⭐️ 8.0/10
3. [40C3：攻破 Starlink 用户终端的漏洞报告与当日修复](#item-tech-news-3) ⭐️ 8.0/10
4. [中国首部人工智能法草案提请人大初次审议](#item-tech-news-4) ⭐️ 8.0/10
5. [Cacti 严重漏洞可免登录创建管理员账户](#item-tech-news-5) ⭐️ 8.0/10

**科技博客**
1. [vLLM-Omni 首日支持 MAGI-2：MoE 扩散推理优化](#item-tech-blog-1) ⭐️ 8.0/10
2. [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](#item-tech-blog-2) ⭐️ 7.0/10

**财经新闻**
1. [2026 年市场回顾：标普 500 创新高后回调，美联储重启加息](#item-finance-news-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Ansible Galaxy 官方仓库被报遭重大入侵](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

一则安全报告称，Ansible 官方 Galaxy 仓库遭到重大入侵，使用该仓库获取自动化内容的团队可能面临供应链风险。评论中引用的通报要求，自 12 月 7 日攻击发生以来直接或通过镜像、缓存下载过 collections 的机构校验其完整性。由于帖子未附报告正文，也没有受影响包名、版本、修复状态或官方确认，现有材料不足以确认具体受影响范围。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是 Ansible 的官方 registry，负责分发 collections 和 roles 等自动化内容，用户通常通过 ansible-galaxy 或 CI 流程将其安装到控制节点和项目中。Lava 研究团队的报告称攻击发生于 12 月 7 日，并指出通过镜像或缓存下载受影响 collections 的机构也应校验完整性。

**「影响」** 对使用 Galaxy 的组织而言，直接后果是需要审计 12 月 7 日以来安装或缓存的 collections 和 roles，核对版本、安装路径与来源并校验完整性；由于通报把镜像和缓存也纳入范围，只检查主仓库的下载记录并不充分。

**「社区讨论」** 评论区提供了排查经验：有用户表示，此前用于列出已安装 collections 和 roles 的版本、路径、来源与日期的说明已失效（原因不明），随后在 Ansible 论坛重新发布；也有人认为软件包仓库当前处于最高风险。另有评论将此次事件与 AI 扩大攻击面、自托管服务的暴露面联系起来，这些只是个人判断，并非对事故范围的确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#ansible`, `#open-source-security`, `#security-incident`, `#package-registry`

---

<a id="item-tech-news-2"></a>
### [OpenSSH 10.7 发布：大量安全修复并首度回应经典密码学不确定性](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 的发布说明称，此版本包含数量空前的缺陷修复，其中一些具有安全影响：从 openssh-10.6 到 10.7 的约 2.5 个月内提交的改动，超过了 2025 年全年的总和。发布说明还把该版本定位为项目对经典密码学日益增长的不确定性的“初步回应”，特别提到有限域密码学和 256 位素域上的椭圆曲线密码学。评论中引用的说明在“我们的重点是……”处被截断，因此仅凭现有摘录无法确认 10.7 具体提供了哪些缓解措施或后续计划。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 是最广泛部署的 SSH 实现之一，其上一版本 openssh-10.6 与 10.7 相隔约 2.5 个月。所谓经典密码学的不确定性，通常指量子计算对有限域与椭圆曲线等公钥算法的潜在威胁；OpenSSH 10.7 被描述为对此的首次回应。

**「影响」** 由于发布说明明确指出部分修复具有安全影响，运维人员和管理员应以 10.7 的完整发布说明为准评估升级，而不能仅依赖被截断的引用片段判断风险范围。评论中提到的 Ubuntu 24.04 后量子密码学 PPA 及其 openssh-pq 包当时仍为 10.6p2，说明希望测试后量子 SSH 的用户在 10.7 发布时可能仍需依赖该第三方打包渠道。

**「社区讨论」** 有评论者认为，在这一层取消压缩值得欢迎，并称压缩造成的关注点分离问题早在密码学隐患之前就已存在；另一名评论者则询问重新转向 ECDSA 是否会让 nonce 重用风险重现，以及是否还需诸如确保虚拟机使用 virtio-rng 之类的运维指引。还有人提出希望只保留一套小而现代的密码学与认证协议子集，以尽量减少受攻击面。

**标签**: `#OpenSSH`, `#security`, `#post-quantum cryptography`, `#SSH`, `#bug fixes`

---

<a id="item-tech-news-3"></a>
### [40C3：攻破 Starlink 用户终端的漏洞报告与当日修复](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 8.0/10

在 40C3 大会上，研究人员披露了对 SpaceX Starlink 用户终端的一次入侵过程，并将漏洞报告给 SpaceX。据演讲和社区转述，SpaceX 在报告提交当天就修复了终端上的 TFTP 守护进程，随后又以 PAC、MDWE 和 seccomp 加固协议栈的其余部分。上述细节目前只见于会议视频与社区讨论，尚无独立文档可核实，悬赏金额等说法同样来自社区转述。

hackernews · ersinesen · 12月28日 13:07 · [社区讨论](https://news.ycombinator.com/item?id=51086990)

**「背景」** Starlink 用户终端是面向个人用户的卫星互联网客户端设备，以较大批量出货、长期在线运行，且固件与协议栈是嵌入式实现，因此成为硬件与嵌入式安全研究的目标。40C3 指第 40 届混沌通讯大会（Chaos Communication Congress），是欧洲黑客社区发布此类攻防研究的常见场合。

**「影响」** 这次修复带来的变化不只是补上一个 TFTP 漏洞：PAC（指针认证）、MDWE（禁止可写内存执行）和 seccomp（系统调用过滤）被引入协议栈，同类攻击今后需要先绕过这些缓解措施。依赖该终端作为接入设备的用户，可关注固件更新是否包含这些加固项。

**「社区讨论」** 有评论者（george\_max）称 SpaceX 当日完成修复、支付了 10 万美元并邀请两名学生前往雷德蒙德协助加固协议栈，同时以多数 IoT 和路由器厂商要数月才回复首封邮件作对比；这些属于社区转述和主观评价，未经独立核实。另一位评论者（walrus01）指出，视频约 34:30 处特意说明报告提交当天 TFTP 守护进程即被修复。

**标签**: `#security research`, `#Starlink`, `#embedded security`, `#hardware hacking`, `#exploit mitigations`

---

<a id="item-tech-news-4"></a>
### [中国首部人工智能法草案提请人大初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

12 月 28 日，《中华人民共和国人工智能法（草案）》提请十四届全国人大常委会第二十六次会议初次审议。草案共 6 章 81 条，涉及人工智能发展、治理和国际合作，并为各行业应用发展预留制度空间；提出建立人工智能协调机制、覆盖全生命周期的安全风险防治体系、分级分类治理机制和动态适应的监管体系，并对不履行安全义务、导致安全风险或严重后果的行为明确法律责任。草案目前仍处于初次审议阶段，具体义务和处罚细节尚待后续审议明确。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 全国人大常委会是全国人大的常设机关，自 1954 年起设立，行使包括立法在内的职权。公开报道将这份草案定位为人工智能领域的基础性、综合性立法，此次提交一审的是 6 章 81 条的完整草案框架，而非最终法律文本。

**「影响」** 若草案按现有框架通过，在中国开发或部署人工智能系统的机构将面临覆盖全生命周期的安全风险防治义务，并需按分级分类规则接受监管；不履行安全义务并造成安全风险或严重后果的，草案明确了法律责任。由于当前仍为初次审议，相关机构尚不能据此确定最终合规要求。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Standing_Committee_of_the_National_People&#x27;s_Congress">Standing Committee of the National People&#x27;s Congress - Wikipedia</a></li>
<li><a href="https://www.globaltimes.cn/page/202612/1377019.shtml">China &#x27;s draft AI Law submitted to NPC Standing Committee for 1 st...</a></li>
<li><a href="https://ai.intlaws.com/en/legislation/ai-law-draft-first-reading-npc-2026/">Draft AI Law of the PRC submitted for first reading at the ...</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#China`, `#AI policy`, `#legislation`, `#risk governance`

---

<a id="item-tech-news-5"></a>
### [Cacti 严重漏洞可免登录创建管理员账户](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 网络监控工具存在一个严重漏洞：在 nginx 未先检查文件是否存在便将请求交给 PHP-FPM 的配置下，攻击者无需登录即可创建永久管理员账户。公告列出 1.2.0 至 1.2.31 为受影响版本，评分为 9.8，目前尚无修复版本，也没有 CVE 编号，以 GHSA-qpc4-4j9q-wc9g 跟踪。概念验证代码已经公开，但尚无确认的攻击事件发生；研究人员在实验室中复现了该漏洞，并有三种配置可以阻止攻击。

telegram · zaihuapd · 12月28日 13:57

**「背景」** 这类漏洞取决于 nginx 与 PHP-FPM 的请求转交方式：nginx 可将特定请求交给 PHP-FPM 执行，如果在转交前不确认目标文件是否存在，最终处理行为就受 PHP-FPM 路径配置影响。公告建议的限制访问、在 PHP 位置添加文件存在检查以及设置 cgi.fix\_pathinfo=0，都是针对这一处理链的防护措施。

**「影响」** 在受影响配置下，未认证攻击者可直接获得 Cacti 的永久管理员权限，而公开的概念验证代码降低了利用门槛。由于尚无修复版本，受影响部署目前只能依靠配置缓解措施，并应审查现有账户和 SNMP 字符串是否已被篡改。

**标签**: `#Cacti`, `#security vulnerability`, `#nginx`, `#PHP-FPM`, `#network monitoring`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM-Omni 首日支持 MAGI-2：MoE 扩散推理优化](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** MAGI-2 是 482B 参数的视频与立体声联合扩散 Transformer，36 个 MoE 层包含 463.86B 路由专家，但视频 token 路径单次前向仅激活 26.72B 参数，部署难点在于专家容量、注意力开销与跨卡通信。

**「方案」** vLLM-Omni 按路由头切分专家：16 个头各从 256 个专家中选 8 个，8 路 Ulysses 下每卡持有两个头及其 512 个专家，两次 all-to-all 只交换每头 512 维向量。FlashInfer 把路由专家由 BF16 改为 NVFP4，峰值显存从 173.42 降至 89.41 GiB，耗时仅从 113.36 变为 111.58 秒，但相对原生 BF16 的 RGB 平均绝对误差达 7.23（MXFP8 为 2.37），且是单次测量、未评估音频质量。Sol-Attn 以分块近似降低视频注意力开销，在 93,795 个 token 上较 FlashAttention-2 快 3.55 倍（RTX PRO 6000）和 3.31 倍（RTX 5090），但 H100 上预取窗口缩短导致 6.25% 的拷贝未及时完成；交错驻留层与双缓冲可掩盖拷贝，然而 B200 上驻留层从 8 增至 22 仅使每步省 16.9 毫秒，却增加初始加载。8 卡 B300 优化后的中位耗时从 131.12 降至 120.57 秒（8.0%），4 卡从 306.87 降至 246.03 秒（19.8%），但布局同时改变，不能将差异单独归因于卡数。

**「启示」** 此类联合音视频 MoE 扩散模型的高效推理依赖显存、通信、预取时机与稀疏精度的联合权衡，量化或稀疏注意力的收益必须用多次端到端测量和输出校验来确认。

**标签**: `#Mixture-of-Experts`, `#diffusion-model inference`, `#quantization`, `#GPU performance`, `#vLLM-Omni`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：跨硬件平台的高性能可靠 RL 训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 强化学习训练需要训练与 rollout 并行，但权重同步、长序列调度和训练—推理概率不一致，常成为扩展与可靠性的瓶颈。

**「方案」** vime v0.4.0 对训练循环做协同优化。它将请求调度与样本处理分散到多个 Ray 节点，由全局调度器汇总样本组，并结合 PipelineRL 在权重同步时暂停解码、保留 KV cache；作者在 2×16 NPU 上运行 GRPO（Qwen3.5-35B-A3B），每步 rollout 由 451.65 秒降至 383.24 秒，端到端吞吐提升 19.22%。权重更新接入 vLLM 原生 Weight Transfer，并采用稀疏增量同步，仅发送相对上次快照变化的权重及索引；在 Qwen3-30B-A3B 初始同步后的三次更新中（未打包），平均传输量从 56.87 GiB 降至 0.38 GiB，同步时间从 31.63 秒降至 12.58 秒。在线投机解码使 DSpark、EAGLE3 草稿模型随策略更新；在 8 卡 30 轮 GRPO 实验中，DSpark 将 rollout 提速 2.02 倍、整步提速 1.21 倍。发布还提供权重校验、轨迹回放和分数中心化工具，加入请求级恢复、引擎重启与检查点回滚，并新增原生 Ascend NPU 支持和 ROCm 改进；作者指出稀疏同步仍为未打包传输，打包有望进一步降低通信开销。

**「启示」** 作者的核心主张是，调度、权重同步、投机解码与一致性工具需作为整体设计，才能让 RL 训练随集群和硬件扩展而更高效可靠；不过基准来自团队自身发布，尚待独立验证。

**标签**: `#reinforcement learning`, `#vLLM`, `#weight synchronization`, `#speculative decoding`, `#distributed training`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [2026 年市场回顾：标普 500 创新高后回调，美联储重启加息](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 7.0/10

CNBC 在年终回顾中称，标普 500 指数 2026 年从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘历史新高，但 11 月出现回调，随后在年底前再度反弹。美联储在通胀持续高于 2%目标后于 9 月加息，这是 2023 年以来首次，并在 12 月再次加息，将基准隔夜贷款利率上调至 4.00%—4.25%的区间。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 这一年市场先受 AI 投资热情推动，随后又面对关税不确定性、伊朗战争引发的能源供应中断以及利率上升。

**「影响」** 伊朗战争导致霍尔木兹海峡航运量从开战到 12 月 20 日骤降近 96%，直接推高美国汽油价格：3 月下旬达到每加仑 3.98 美元，高于 2 月下旬的 2.98 美元；平安夜回落至 3.35 美元，仍比一年前高 50 美分。

**标签**: `#S&P 500`, `#AI investment`, `#Nvidia`, `#oil supply disruption`, `#Federal Reserve`

---
{% endraw %}
