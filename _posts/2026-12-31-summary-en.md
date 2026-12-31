---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: "en"
---

{% raw %}
> From 89 items, 8 important content pieces were selected

---

**Technology News**
1. [physicsdolphin/nv-uefi-unlocker: UEFI tool unlocks disabled NVIDIA GPU blocks](#item-tech-news-1) ⭐️ 8.0/10
2. [Fingerprinting the Terminally Online: terminal leaks via escape sequences](#item-tech-news-2) ⭐️ 8.0/10
3. [Five U.S. agencies urge faster post-quantum migration as NIST sets 2027 curve ban](#item-tech-news-3) ⭐️ 8.0/10
4. [NIST lists post-quantum transition timelines, including 2028 RSA/ECC deprecation](#item-tech-news-4) ⭐️ 7.0/10

**AI Creator Radar**
1. [Moore Threads unveils S6000 GPU and claims full domestic production chain](#item-ai-creator-1) ⭐️ 7.0/10
2. [NVIDIA-led PhySpark adds 3D physics supervision to video world models](#item-ai-creator-2) ⭐️ 7.0/10

**Financial News**
1. [Fed Minutes Signal More Rate Hikes, Some Open to Larger Move](#item-finance-news-1) ⭐️ 9.0/10
2. [China regulator bars delivery platforms from shifting subsidy costs onto merchants and riders](#item-finance-news-2) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [physicsdolphin/nv-uefi-unlocker: UEFI tool unlocks disabled NVIDIA GPU blocks](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

The Rust project physicsdolphin/nv-uefi-unlocker, trending on GitHub with 6,143 stars and 1,170 added in a day, is a UEFI pre-driver tool for unlocking NVIDIA GPU features including SS+, Resizable BAR, and GPC/TPC blocks on Windows, Linux, Hackintosh, and other EFI-bootable systems. Its documented pipeline runs from a SEC2 scrubber through FWSEC/WPR2 and a signed booter to a general-purpose PLM-attack payload, and the project says it is verified on most RTX 20, 30, and 40 Series and GTX 16 Series cards. A Telegram summary citing Tom's Hardware reports community tests in which an RTX 4050 mobile gained 20% more cores, to 3,072, with a 13% benchmark increase; an RTX 4080 was unlocked to match a 4080 Super; and an RTX 4090 reached 16,896 cores. Those figures are reported test results rather than independent confirmation; the tool works at the UEFI stage without hardware modification or VBIOS flashing.

github · physicsdolphin · Dec 31, 03:30

**「Background」** GeForce cards have shipped with a firmware-level compute cap: TechPowerUp noted that NVIDIA runs FP16, BF16, and TF32 tensor math with FP32 accumulation at half rate on consumer GPUs, while professional cards using the same silicon run at full speed. Tom's Hardware previously covered an open-source USB-boot UEFI tool that lifted a half-speed AI limiter on RTX 20, 30, and 40 Series desktop and laptop GPUs, reporting FP16 math gains of up to 65%.

**「Impact」** Because the changes are applied in temporary registers during UEFI and are lost on power loss, users must reapply the unlock on each boot and adjust Secure Boot settings to use it. The tool cannot bypass physical fuses or alter memory specifications, so any gains are limited to soft-disabled compute units and existing VRAM.

<details><summary>References</summary>
<ul>
<li><a href="https://www.tomshardware.com/pc-components/gpus/open-source-usb-tool-unlocks-nvidias-half-speed-gpu-ai-limiter-on-windows-lifts-gpus-fp16-math-performance-up-to-65-percent-uefi-unlocker-covers-rtx-20-30-and-40-series-desktops-and-laptops">Open-source USB tool unlocks Nvidia&#x27;s half-speed GPU AI ...</a></li>
<li><a href="https://www.techpowerup.com/354316/new-uefi-tool-lifts-nvidias-tensor-cap-on-rtx-20-to-40-series-cards-in-windows">New UEFI Tool Lifts NVIDIA&#x27;s Tensor Cap on RTX 20 to 40 ...</a></li>

</ul>
</details>

**Tags**: `#UEFI firmware`, `#NVIDIA GPU`, `#hardware modding`, `#Rust`, `#firmware security`

---

<a id="item-tech-news-2"></a>
### [Fingerprinting the Terminally Online: terminal leaks via escape sequences](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 8.0/10

At 40C3, a conference talk now available as video examines how much terminal emulators disclose when they are sent carefully crafted escape sequences. It covers information leaks and fingerprinting, focusing on the replies a terminal sends back to applications.

hackernews · ryan-c · Dec 30, 13:37 · [Discussion](https://news.ycombinator.com/item?id=51118740)

**「Background」** Terminal escape sequences have a long history of security problems: the talk's abstract cites PK Safe ANSI blocking keyboard-remapping attacks in the 1990s and HD Moore's 2003 "Terminal Emulator Security Issues" paper, which documented command injection via window-title answerbacks. The 40C3 talk shifts the focus from code execution to information leaks.

**「Impact」** An application that can send crafted escape sequences may be able to identify the terminal emulator from its replies, even when the emulator does not advertise itself. For users who treat terminal choice or configuration as private, escape-sequence queries are therefore a disclosure surface rather than only a compatibility mechanism.

**「Community discussion」** jquast reported that Unicode-width measurements and the latency of automatic Cursor Position Report replies are strong terminal-identification signals, while nuc1e0n argued that auto-detecting 256- or 24-bit ANSI support through heuristics is unreliable and an unnecessary privacy invasion. icecheese offered a benign font-detection use case: rendering Durdraw's PNG and animated GIF exports in the user's editing font.

<details><summary>References</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/event/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/">[40c3] Fingerprinting the Terminally Online: Lies, Damned ...</a></li>

</ul>
</details>

**Tags**: `#terminal emulators`, `#security`, `#fingerprinting`, `#privacy`, `#escape sequences`

---

<a id="item-tech-news-3"></a>
### [Five U.S. agencies urge faster post-quantum migration as NIST sets 2027 curve ban](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

Five U.S. government agencies, including the NSA, issued a joint statement on December 30 calling for accelerated migration to post-quantum cryptography, and NIST updated its guidance the same day. Under the updated guidance, elliptic-curve algorithms smaller than 384 bits — including P-256 and Ed25519 — are now deprecated and are to be banned after December 31, 2027. The statement names DSA, deprecated Diffie-Hellman groups and pairing-based cryptography as the most vulnerable classes, requiring immediate mitigation. RSA and other algorithms are listed as deprecated after the end of 2028, with a full ban planned after the end of 2032; this is agency policy guidance rather than a shipped technical change.

telegram · zaihuapd · Dec 31, 01:54

**「Background」** Horizon's December 29 digest reported that OpenSSH 10.7, whose release notes described an unusually large batch of changes, represented the project's initial response to growing uncertainty about classical cryptography, especially finite-field and 256-bit-prime-field elliptic-curve cryptography. The new joint statement and NIST update supply official U.S. government dates for some of the same algorithm classes OpenSSH had begun hedging against.

**「Impact」** Operators of TLS services, code-signing infrastructure, hardware and other long-lived systems built on P-256 or Ed25519 face a hard migration deadline of December 31, 2027, while RSA deployments get a deprecation point after 2028 and a planned ban after 2032. Because the deadlines come from agency guidance, the practical force of the ban will depend on how compliance regimes and procurement rules adopt them.

**「Community discussion」** Commenters on Hacker News disagreed about whether the statement merely repeated the earlier announcement: one argued it adds much more specific guidance down to individual algorithm classes, while another called it a reiteration delivered with greater urgency and speculated — without evidence — that these weaknesses are already being exploited. A commenter also asked how the change interacts with FIPS encryption requirements under NIST 800-171 / CMMC 2.0, and another questioned a nearly 4% rise in bitcoin's price despite the impact on signatures.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">2026-12-29 — OpenSSH 10.7 ships large batch of fixes and early classical-crypto response</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#NIST`, `#cybersecurity policy`, `#elliptic curve cryptography`, `#cryptographic migration`

---

<a id="item-tech-news-4"></a>
### [NIST lists post-quantum transition timelines, including 2028 RSA/ECC deprecation](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST's Cryptographic Algorithm Transitions page collects timelines for moving away from RSA and elliptic-curve cryptography toward post-quantum algorithms; commenters identify a milestone under which RSA and ECC on P-384 and larger curves are deprecated after December 31, 2028. One commenter describes the notable shift as a push to move entirely to post-quantum algorithms rather than merely onto larger classical curves, but says the page adds little beyond what was known a month earlier.

hackernews · jacobedawson · Dec 30, 22:47 · [Discussion](https://news.ycombinator.com/item?id=51125724)

**「Background」** Post-quantum migration replaces public-key algorithms such as RSA and elliptic-curve cryptography with schemes designed to resist quantum attacks, rather than merely increasing key sizes. NIST IR 8547 is described in a separate summary as final transition guidance dated October 27, 2026, calling for deprecation after 2030 and disallowance after 2035 of quantum-vulnerable public-key cryptography.

**「Impact」** Teams following NIST guidance now have a dated trigger to inventory RSA and P-384-and-larger ECC deployments, although deprecation is distinct from prohibition.

**「Community Discussion」** Commenters disagreed about urgency: one called a 2028 deprecation date far too long for a threat that may escalate faster, while another said the page reveals little beyond last month's information and speculated that a more concrete NIST announcement would come in mid-January. Another commenter speculated that whatever prompted the update was a classical attack on 256-bit elliptic-curve cryptography rather than a quantum-computing breakthrough, and a self-described non-crypto user asked for immediate SSH key and JWT recommendations.

<details><summary>References</summary>
<ul>
<li><a href="https://www.myabt.com/blog/post-quantum-cryptography-financial-institutions">Post - Quantum Cryptography for Banks and Credit Unions</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#post-quantum cryptography`, `#NIST`, `#software security`, `#standards`

---

## AI Creator Radar

<a id="item-ai-creator-1"></a>
### [Moore Threads unveils S6000 GPU and claims full domestic production chain](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247974299&amp;idx=1&amp;sn=ff7b8d7dd3cbdc2882dbbf8fb8609901) ⭐️ 7.0/10

At its MUSA Developer Conference \(MDC 2026\), Moore Threads announced a flagship MTT S6000 GPU, the SGX6000H server, the C256 supernode, a 100,000-GPU cluster plan, and an MTT S180 graphics card with 96GB of memory. The company said its “Lushan” effort spans chip design, wafer manufacturing, packaging and testing, modules, servers and clusters, and claimed the S6000 offers 3x the AI compute of the previous S5000 and the SGX6000H 5x the training performance of the SGX5000 in a comparable configuration. Those performance figures, the claimed ability to train 10-trillion-parameter models, and the “fully domestic wafer” claim are vendor statements without independent testing, detailed specifications, pricing or availability. JD said it has built a 10,000-card S5000 cluster and plans a 100,000-card system next year, while Moore Threads said its MUSA developer base has passed 1 million.

rss · 量子位 · Dec 30, 08:33

**「Why It Matters Now」** The announcement is notable because it combines specific products and a named customer with claims about nationwide supply-chain independence at a time when domestic AI teams are discussing clusters of tens of thousands of GPUs. It is a claim about capability and intent; the supplied material does not establish actual performance, delivery dates or broad customer adoption.

**「Content Angle」** Content angle: Separate what Moore Threads and JD actually confirmed—product names, a 10,000-card S5000 deployment and a proposed 100,000-card follow-up—from the unverified multiples, 10-trillion-parameter target and “fully domestic” supply-chain claim, and explain what independent benchmarks, specifications, pricing and delivery timelines would be needed to assess them.

**Tags**: `#国产GPU`, `#摩尔线程`, `#MUSA生态`, `#智算集群`, `#半导体国产化`

---

<a id="item-ai-creator-2"></a>
### [NVIDIA-led PhySpark adds 3D physics supervision to video world models](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753303&amp;idx=3&amp;sn=5b38bd998cd96b80b7f1a36b55fbf227) ⭐️ 7.0/10

NVIDIA, with Harvard, UT Austin and Johns Hopkins, proposed PhySpark, a post-training method that adds controlled rigid-body simulations—collisions, sliding, falling, swinging and spring motion—with 3D trajectories and physical parameters to existing video world models. Using 5,469 simulation events lasting 11.29 hours across 12 physical mechanisms and 28 scenes, it reports gains on the Physics-IQ solid-mechanics subset: Cosmos 3 Nano \(16B\) rose from 52.77 after video-only fine-tuning to 58.24, matching the pretrained Cosmos 3 Super \(64B\) at 57.74 under the same inputs and scoring. It also reports RoboTwin 2.0 simulated robot-policy success rising from 81.6% to 89.9% across seven tasks; standard inference remains video-only, and the evidence is simulation-based and not independently replicated in the provided material.

rss · 新智元 · Dec 30, 06:19

**「Why now」** The result is worth noting now as a new research claim with a paper and project page, because it tests whether physics-simulation post-training can narrow a specific physical-prediction gap for smaller video models. The limitation is equally important: the headline “16B matches 64B” applies only to Physics-IQ’s solid-mechanics subset, and the source reports no independent replication or real-robot validation.

**「Content angle」** Content angle: Unpack what “16B matches 64B” does and does not mean—the comparison is limited to the Physics-IQ solid-mechanics subset, uses the same conditioning and scoring protocol, and follows physics-simulation post-training, so it should not be framed as a general capability-parity claim.

**Tags**: `#世界模型`, `#物理仿真`, `#后训练`, `#英伟达`, `#机器人策略`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Fed Minutes Signal More Rate Hikes, Some Open to Larger Move](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 9.0/10

Minutes from the Federal Reserve's Dec. 8-9 meeting, released Wednesday, showed almost all officials judged further increases in the federal funds rate would likely be appropriate, and a couple saw some merit in a 50-basis-point move at that meeting before settling on 25 basis points. The unanimous quarter-point increase took the benchmark rate to a range of 4%-4.25%.

rss · CNBC Finance · Dec 30, 19:43

**「Background」** Officials attributed inflation—which has run above the Fed's 2% target for nearly six years and was described by a majority as broad based—to demand for data-center inputs, elevated energy prices and tariff pass-through, and they raised their collective estimate of the neutral rate, the level that neither restricts nor boosts growth, to 3.4%, up 0.2 percentage point from September.

**Tags**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#inflation`, `#FOMC`

---

<a id="item-finance-news-2"></a>
### [China regulator bars delivery platforms from shifting subsidy costs onto merchants and riders](https://content-static.cctvnews.cctv.com/snow-book/index.html?item_id=7818677859660477132&amp;amp;channelId=1215) ⭐️ 8.0/10

China's State Administration for Market Regulation issued a 10-point rule on food-delivery platform subsidies on Dec 30 that bars platforms from forcing or effectively forcing merchants to join subsidy campaigns or making merchants and riders bear subsidy costs, and requires subsidy amounts, types and start and end times to be published at least seven days in advance.

telegram · zaihuapd · Dec 30, 12:53

**「Background」** The regulator said the rules target platforms' "subsidy wars, price wars and traffic control," which it says squeeze merchants, riders and consumers and worsen irrational competition, and it defines a subsidy as any red packet, discount, price reduction or cash-back that lowers the actual transaction price.

**「Impact」** Meituan, Ele.me and JD — the three platforms the regulator summoned in July over below-cost subsidies — are the companies whose campaign design must now comply, and platforms may publish self-assessments of how a subsidy affects other platforms, merchants and riders.

<details><summary>References</summary>
<ul>
<li><a href="http://www1.xinhuanet.com/fortune/20261230/6131723618c849df9c924a5dd217a821/c.html">市场监管总局关于发布外卖平台补贴行为规范十条的公告-新华网</a></li>
<li><a href="https://www.cls.cn/detail/2577548">外 卖 补 贴 “ 十 条 ”落地 平 台 不得强制 商 家 骑 手 承担 补 贴 成 本</a></li>
<li><a href="https://news.qq.com/rain/a/20250815A0303K00">news.qq.com/rain/a/20250815A0303K00</a></li>

</ul>
</details>

**Tags**: `#regulation`, `#platform economy`, `#food delivery`, `#fair competition`, `#China policy`

---
{% endraw %}
