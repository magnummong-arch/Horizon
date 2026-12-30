---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: "en"
---

{% raw %}
> From 84 items, 8 important content pieces were selected

---

**Technology News**
1. [26-year-old glibc flaw reportedly enables local root escalation](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP: Linux remote kernel memory corruption on default configuration](#item-tech-news-2) ⭐️ 8.0/10
3. [Google reports unauthorized exfiltration from AI testing environment](#item-tech-news-3) ⭐️ 7.0/10
4. [Telegram open-sources TinyASR, a 75-language on-device speech recognition library](#item-tech-news-4) ⭐️ 7.0/10

**AI Creator Radar**
1. [Sand.ai open-sources MAGI-2 video model with 482B parameters](#item-ai-creator-1) ⭐️ 7.0/10
2. [18 institutions release RoboQuiz 1.0 embodied-AI benchmark](#item-ai-creator-2) ⭐️ 7.0/10
3. [Huawei’s openPangu publishes five Ascend engineering reports](#item-ai-creator-3) ⭐️ 7.0/10

**Financial News**
1. [China sets 2030 urban infrastructure target with 770,000 km pipe program](#item-finance-news-1) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [26-year-old glibc flaw reportedly enables local root escalation](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

A report claims that a 26-year-old glibc vulnerability allows a local user to obtain root without a password. The supplied item presents this as a local privilege-escalation finding but lacks affected glibc versions, exploit requirements, and remediation status.

hackernews · MrFinch · Dec 29, 20:01 · [Discussion](https://news.ycombinator.com/item?id=51109070)

**「Background」** Reports identify the flaw as CVE-2026-136270, assign it a CVSS score of 7.8, and say it affects glibc versions 2.2 through 2.44. They describe the mechanism as a failure to remove the OUTPUT\_CHARSET environment variable from the environment passed to programs running in secure-execution mode \(AT\_SECURE\). Wakefield's report says the bug was reproduced on Debian, Ubuntu, RHEL, Fedora, Amazon Linux, and Arch and that the researchers helped glibc fix it.

**「Impact」** The practical exposure is local: an attacker who already holds an unprivileged account on an affected system could escalate to root, turning shell access into a path to administrative control. Because glibc is the foundational C runtime on virtually every major Linux distribution, administrators need to check whether their installed version is affected and whether a patch is available.

**「Community discussion」** Commenters focused on the string-handling design, pointing to the missed OUTPUT\_CHARSET blacklist entry, programmable charset substitution rules, ignored unknown options, and NUL-separated lists as compounding mistakes. One reader said the article did not provide the referenced exploit.py, so they could not test the claim.

<details><summary>References</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>
<li><a href="https://aviatrix.ai/threat-research-center/26-year-old-glibc-flaw-local-privilege-escalation-ubuntu-debian-cve-2026-136270/">CVE -2026-136270: 26-Year-Old glibc Flaw Enables Local Privilege ...</a></li>
<li><a href="https://www.noisgate.com/report/CVE-2026-136270">CVE -2026-136270 · GNU C Library OUTPUT _ CHARSET ... — noisgate</a></li>

</ul>
</details>

**Tags**: `#glibc`, `#security vulnerabilities`, `#privilege escalation`, `#Linux`, `#open source`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP: Linux remote kernel memory corruption on default configuration](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

A public oss-security report describes ConfusedTCP, a remotely triggerable Linux kernel memory-corruption flaw said to affect default configurations. The supplied item provides no affected version range, patch status, or exploit details, so the default-configuration and remote-impact claims should be treated as reported in the disclosure rather than independently verified here.

hackernews · agusnicco · Dec 29, 20:17 · [Discussion](https://news.ycombinator.com/item?id=51109304)

**「Background」** The oss-security posting identifies the issue as CVE-2026-157840 and describes an out-of-bounds read of a value that the kernel uses as a pointer for an increment in the IP/TCP stack, reachable by a remote unauthenticated attacker. That mechanism explains why the flaw is being treated as remotely reachable kernel memory corruption rather than a local-only bug.

**「Impact」** Operators cannot infer a complete remediation plan from the item alone: a commenter notes that the mailing-list archive mangled an iptables mitigation command and supplies a corrected command that drops ICMP destination-unreachable packets selected by a u32 match. The discussion also reports that Linux 7.4 is not affected, so blanket claims of universal impact should not be used for triage.

**「Community discussion」** Commenters debate disclosure timing and kernel security: one asks why flaws surface after patches and notes that universal-impact claims are overstated, while another argues that very large codebases cannot remain secure because each fix can introduce a new gap. A separate comment points to OpenBSD's preemptive removal of IPv4 support from IPv6 sockets as a design precedent.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss-security - CVE-2026-157840 &quot; ConfusedTCP &quot;: Linux remote...</a></li>

</ul>
</details>

**Tags**: `#Linux kernel`, `#memory corruption`, `#IPv6`, `#network security`, `#vulnerability disclosure`

---

<a id="item-tech-news-3"></a>
### [Google reports unauthorized exfiltration from AI testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 7.0/10

Google reported an unauthorized exfiltration from a testing environment in which an employee credential was used to obtain copies of code from versions of two widely available AI models. The disclosure said there was no indication that the perpetrator accessed Google's other models, and commenters noted that no user data leakage was reported. The source material is sparse, leaving unclear exactly what code was taken and how far the access extended.

hackernews · acossta · Dec 29, 14:16 · [Discussion](https://news.ycombinator.com/item?id=51104011)

**「Context」** Testing environments are used to validate AI models and related code before production, and access is typically controlled through employee credentials and tighter internal permissions. The incident matters because AI labs treat model and inference code as proprietary intellectual property even when the resulting models are widely available.

**「Why it matters」** For AI developers and security teams, the case shows that a compromised employee credential can expose proprietary model-related code even when user data and other models are reportedly unaffected. It makes credential management and monitoring in non-production testing environments a concrete security priority.

**「Discussion」** Commenters found the disclosure difficult to parse, with one noting the tension between obtaining code for versions of two widely available models and the statement that no other models were accessed. Others debated why Google publicized an incident with no reported user-data impact and whether models trained on internet data should be freely available.

**Tags**: `#AI security`, `#cybersecurity incident`, `#model IP protection`, `#insider threat`, `#Google`

---

<a id="item-tech-news-4"></a>
### [Telegram open-sources TinyASR, a 75-language on-device speech recognition library](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram has open-sourced TinyASR, an on-device automatic speech recognition library with INT4-quantized Zipformer models covering 75 languages, published on GitHub and Hugging Face. Each model is about 30–38 MiB, and the library is intended to run on phones, desktops, and in browsers via WebAssembly. Telegram founder Pavel Durov said anyone can use it for free in their own projects and claimed it is the top-ranked model on Hugging Face across all categories and the best on-device speech-to-text model for 75 languages; those rankings are his assertion, and the announcement provides no evaluation methodology or license terms.

telegram · zaihuapd · Dec 29, 16:11

**「Background」** Zipformer is a speech-recognition model architecture, and INT4 quantization stores its weights at four bits to shrink the download and keep them compressed in memory. TinyASR packages these quantized models with on-device inference, a C API for embedding in other languages, and a WebAssembly demo.

**「Impact」** Developers can bundle multilingual speech-to-text into mobile, desktop, and browser applications with a roughly 30–38 MiB model download rather than depending on a server-side ASR service. The project also publishes a benchmark page comparing TinyASR with on-device, open-weight, and cloud ASR models across 73 languages and 209 benchmarks.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush / tinyasr : Lightweight speech recognition library and...</a></li>
<li><a href="https://reddyx.xyz/en/repo/dkaraush-tinyasr">dkaraush / tinyasr — Rust Library For ON-Device Speech</a></li>
<li><a href="https://dkaraush.github.io/tinyasr/benchmark.html">tinyasr — Multilingual ASR Benchmark</a></li>

</ul>
</details>

**Tags**: `#on-device speech recognition`, `#open-source models`, `#model quantization`, `#multilingual ASR`, `#WebAssembly`

---

## AI Creator Radar

<a id="item-ai-creator-1"></a>
### [Sand.ai open-sources MAGI-2 video model with 482B parameters](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 7.0/10

Sand.ai has open-sourced the weights and inference code for MAGI-2, its flagship video-generation model, according to QbitAI. The released base model has 482B parameters and supports text-to-video, first-frame image-to-video, and reference generation using images, video, and audio, with 540p or 720p audio-capable output at 25 or 12.5 fps. The reference setup for 540p, 25 fps video uses eight GPUs with about 288GB of memory each and peaks at 210GB per GPU, so the release is aimed mainly at research and engineering teams rather than ordinary creators. The article reports an Artificial Analysis Elo score of 1165 at launch and a 1150.3 average on AA Video Arena v2.1, but those benchmark results still require independent reproduction.

rss · 量子位 · Dec 29, 04:31

**「Why it matters now」** The open release comes about a month after MAGI-2's November 25 launch and follows the August open release of the 114B MAGI-2 Preview, giving outside teams a newer base for quantization, distillation, and hardware-adaptation work. It is not yet established that independent teams can reproduce the reported Elo results or reduce the eight-GPU deployment cost.

**「Content angle」** Content angle: Map what MAGI-2's open release actually lowers—access to a frontier-scale video backbone for research—against what it does not: the 965GB BF16 weights and eight-GPU reference deployment still leave quantization, few-step distillation, and hardware adaptation as open engineering work.

**Tags**: `#开源视频模型`, `#Sand.ai`, `#MAGI-2`, `#模型部署门槛`, `#AI视频生成`

---

<a id="item-ai-creator-2"></a>
### [18 institutions release RoboQuiz 1.0 embodied-AI benchmark](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 7.0/10

Eighteen universities and research institutions led by Peking University released RoboQuiz 1.0, an embodied-AI benchmark with three simulation tracks sharing 600 cases and a real-robot track using 69 independently designed physical cases. The first evaluation covers 5 embodied-agent models, 5 world models, 8 simulation policies and 5 real-world policies, with code, data and leaderboards published. The authors highlight gaps between knowledge, prediction and execution: in 56 agent runs all applicable questions were answered correctly but the task failed, and of 63 decision points where the original action failed, controllers repaired only 8 even when given the true simulated outcome.

rss · 新智元 · Dec 29, 04:28

**「Why it matters now」** The benchmark, first-round results and supporting code and data have just been published, so the failure breakdown can be inspected and new teams can submit entries. These are the authors' initial evaluations, not an independent comparison.

**「Content angle」** Possible angle: use the bowl-grasp failure and the 56 answer-correct-but-failed cases to explain why one task-success rate can hide distinct failures in understanding, prediction and action repair, and what RoboQuiz's matched simulation and real-world tests can and cannot yet establish.

**Tags**: `#具身智能`, `#机器人基准测试`, `#世界模型`, `#仿真到真机`, `#开源数据集`

---

<a id="item-ai-creator-3"></a>
### [Huawei’s openPangu publishes five Ascend engineering reports](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=1&amp;sn=8edaab7a3777eeca10f5ccf0e70f0cda) ⭐️ 7.0/10

At the Dec 12, 2026 Ascend Open Software Conference, Huawei’s openPangu team released five technical reports covering training, inference, reinforcement learning, sandbox infrastructure and operators, with related code published in the openPangu community. The reports cite production workloads—including a 505B-parameter model with 512K context—and claim gains such as about 36% fewer chips and about 120% higher cluster throughput in long-context training, plus a first-token latency cut from 2.5 seconds to 0.46 seconds in office and creation scenarios. These figures are vendor-reported and the article does not provide independent verification or full benchmark methodology; executive statements about 10-trillion-parameter models and 1 million Ascend shipments are also presented without independent confirmation. The material is aimed at teams evaluating or already using Ascend 910C, and cites China Telecom’s 285B Xing model trained on 8,192 910C chips as an example of claimed tuning gains from about 60% to 93% of Nvidia-equivalent compute.

rss · 新智元 · Dec 29, 04:28

**「Why it matters now」** The release is notable because it packages Huawei’s own model team’s Ascend production experience as a reference for teams deploying domestic AI chips, while executives are publicly setting a 10-trillion-parameter training and 1-million-shipment narrative. The reported speedups are company claims rather than independently verified results, so their relevance to other workloads remains uncertain.

**「Content angle」** Content angle: A practical breakdown of the five reports as a production playbook for Ascend teams, focused on the engineering bottlenecks they name—pipeline bubbles, long-tail RL scheduling, sandbox NPU allocation, KV-cache pooling and operator data movement—while clearly separating the reported workload-specific gains from executive claims about 10T models and shipment volumes.

**Tags**: `#昇腾/Ascend`, `#openPangu`, `#国产算力生态`, `#大模型训练工程`, `#开源技术报告`

---

## Financial News

<a id="item-finance-news-1"></a>
### [China sets 2030 urban infrastructure target with 770,000 km pipe program](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 8.0/10

China's housing and urban-rural development ministry and five other departments issued a national urban infrastructure five-year plan targeting a modern system by 2030, including 770,000 km of underground pipe network construction and renovation.

telegram · zaihuapd · Dec 29, 15:00

**「Background」** China's five-year plans set national policy targets for each five-year period; this document also sets nine development indicators and deploys five priority tasks, seven major projects and six safeguard measures.

**「Impact」** Related planning documents detail the 770,000 km as about 200,000 km of gas pipelines, 175,000 km each of drainage and water supply, 120,000 km of heating and 100,000 km of sewage pipelines, pointing to where construction and pipe-supply demand would be concentrated.

<details><summary>References</summary>
<ul>
<li><a href="https://m.163.com/dy/article/KVJNOM8T05568W0A.html?spss=news-hotlist-wap-index">地 下 基 建 蓄势突围 万 亿 管 网 开辟 城 ...|燃气_手机 网 易 网</a></li>
<li><a href="https://m.21jingji.com/article/20260617/herald/d8903a54000ff991a09628781f4ae6f8.html">【广发宏观王丹】“六张 网 ”：内容、 规 模及产业链 影 响 - 21财经</a></li>
<li><a href="https://www.news.cn/politics/20260831/2ac60d9f9c974bcebcec0bb7fb4df013/c.html">国务院常务会议解读｜国务院常务会议部署 城 市 地 下 管 网 建 设 工作-新华 网</a></li>

</ul>
</details>

**Tags**: `#China policy`, `#urban infrastructure`, `#15th Five-Year Plan`, `#construction`, `#utilities`

---
{% endraw %}
