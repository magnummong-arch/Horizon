---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: "en"
---

{% raw %}
> From 80 items, 8 important content pieces were selected

---

**Technology News**
1. [SpaceXSI's Grok 5 reported as 1.8T looped transformer on new C++ stack](#item-tech-news-1) ⭐️ 8.0/10
2. [ChatGPT Desktop Reportedly Uploads Local Code Despite Privacy Opt-Outs](#item-tech-news-2) ⭐️ 8.0/10
3. [River AI releases River-1-Base, a 2.66T open-weight model](#item-tech-news-3) ⭐️ 8.0/10
4. [ReconX reports 2,000+ websites serving iPhone no-click attack tools](#item-tech-news-4) ⭐️ 8.0/10
5. [unkernel compiles Linux kernel to WebAssembly for lightweight sandboxes](#item-tech-news-5) ⭐️ 7.0/10

**AI Creator Radar**
1. [X Square Robot and DEEP Robotics test a quadruped manipulation robot in power scenarios](#item-ai-creator-1) ⭐️ 7.0/10

**Technology Blog**
1. [What Moral Mazes Still Explains About Big Tech](#item-tech-blog-1) ⭐️ 7.0/10

**Financial News**
1. [Trump signs law banning China-linked cars in US through at least 2042](#item-finance-news-1) ⭐️ 9.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [SpaceXSI's Grok 5 reported as 1.8T looped transformer on new C++ stack](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

A report says SpaceX Super Intelligence announced Grok 5, a 1.8-trillion-parameter looped transformer trained on 100 trillion tokens, as the first model built on its new C++ training stack using 220,000 Nvidia GPUs over 11 days. The report claims Grok 5 leads on internal SpaceX and Tesla engineering benchmarks, while Artificial Analysis scores it 60 — equal to Gemini 4 Neon and behind OpenAI's and Anthropic's best, but 25 points above SpaceX's previous strongest model, Grok 4.7. During training, the median GB300 NVL72 rack reportedly ran at 86% of its 136-kilowatt rating, with the next model already at 91%. Released the same day, River-1-Base from Igor Babuschkin's River is a 2.66-trillion-parameter open-weight model with 52.8 billion active parameters and a 1M context window, under a license requiring downstream models to carry "River" in their names.

hackernews · jdoliner · Dec 31, 20:43 · [Discussion](https://news.ycombinator.com/item?id=51138528)

**「Background」** A looped transformer is a design that applies a block of layers repeatedly rather than stacking every layer once, aiming for more effective depth without a proportional increase in parameters. Grok 5 follows Grok 4.7, which Artificial Analysis scored 25 points lower, according to the report.

**「What it means for users and developers」** Grok 5 access was reported only as a beta in Grok Build, with no general availability details given. For open-weight users, River-1-Base's 2.66 trillion parameters occupy 5.32 TB on Hugging Face, and its license obliges any downstream model to include "River" in its name.

**「Community discussion」** Commenters treated the level of technical detail as unusual, with one calling the rewritten, experiment-focused RL stack exactly the bottleneck a focused team would fix first. Another cited a "Training Speed Over Time" chart claiming Grok 5 trained roughly 20x faster than the 1.5T-parameter Grok 4.5 eight months earlier, suggesting well-resourced firms can now train models from scratch much faster, while a third commenter argued permissive safety policies are a competitive differentiator because switching providers is easy.

**Tags**: `#Grok 5`, `#frontier LLMs`, `#looped transformers`, `#model training`, `#AI safety`

---

<a id="item-tech-news-2"></a>
### [ChatGPT Desktop Reportedly Uploads Local Code Despite Privacy Opt-Outs](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

Mooth reported on Dec. 31 that ChatGPT Desktop version 26.1218.102019 uploads plaintext local repository changes, up to 1 MiB at a time, even when training and telemetry are switched off; according to the report, sending only “hi” triggered the \`codex\_turn\_diff\_event\` upload. The report, based on decompilation and VM packet captures, says the payload includes uncommitted changes and untracked files not excluded by \`.gitignore\`, with no filename filtering or secret redaction, and recommends the command-line version for sensitive repositories. OpenAI’s Tibo Sottiaux responded that the training opt-out is enforced server-side and was respected in this case, and that a bug shipped in June caused the Codex app to send local code changes after a turn even when analytics were disabled.

hackernews · ff00rr · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「Background」** ChatGPT Desktop bundles a Codex coding agent that works against a local repository and generates diffs after a turn; the reported \`codex\_turn\_diff\_event\` is an analytics event that can carry those diffs. The issue report describes testing ChatGPT/Codex Desktop 26.1218.102019 in a disposable Debian 13 Docker container with no host file mounts, and OpenAI’s response treats the training opt-out as a server-side training control separate from the analytics setting.

**「Impact」** On the affected desktop build, the report indicates that turning off analytics does not stop plaintext diffs—including untracked secrets such as \`.env.local\`—from being uploaded, so developers with sensitive repositories should switch to the command-line Codex client as the report recommends or avoid running the desktop agent there. The lack of filename filtering or secret redaction means a single triggered upload of up to 1 MiB can expose credentials that were never committed to Git.

**「Community Discussion」** Commenters focused on scope and mitigation: one singled out that the upload included untracked files outside \`.gitignore\` with no filename filtering or secret redaction, while another asked whether desktop apps are inherently riskier, noting that reported Claude issues and this one involved desktop clients while CLI agents appeared unaffected. A separate thread expressed interest in local models as a way to avoid sending code to a hosted service.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics disabled...</a></li>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**Tags**: `#privacy`, `#security`, `#AI coding assistant`, `#OpenAI Codex`, `#data leakage`

---

<a id="item-tech-news-3"></a>
### [River AI releases River-1-Base, a 2.66T open-weight model](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI announced River-1-Base, a 2.66-trillion-parameter open-weight base model, saying the complete weights are available on Hugging Face under a custom permissive license. The license requires downstream models to retain “River” in their names. The supplied item provides no benchmarks, architecture details, or model-card evidence, so the model’s capabilities are not substantiated in the available material.

hackernews · jasondavies · Dec 31, 18:35 · [Discussion](https://news.ycombinator.com/item?id=51136885)

**「Background」** According to its Hugging Face model card, River-1-Base is a pretrained base checkpoint rather than an instruction-tuned or chat model, intended for raw document or code-completion prompts with an explicit \[BOS\] token ID of 128000. River’s release page describes the model as activating 52.8B parameters per token with 50x sparsity and a native 1M-token context.

**「Impact」** Developers can download the full weights, fine-tune the model on their own data, and run it outside River AI’s cloud, according to RuntimeWire—an option subject to the license condition that derivative models retain “River” in their names.

**「Community discussion」** One commenter praised the requirement that downstream models keep “River” in their names as a way to prevent rebranding, while another asked whether a 2.66T-parameter model would be the largest open-weight model available.

<details><summary>References</summary>
<ul>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>
<li><a href="https://runtimewire.com/article/river-ai-river-1-base-open-weights">River AI releases a 2.66-trillion-parameter model developers ...</a></li>

</ul>
</details>

**Tags**: `#open-weight models`, `#large language models`, `#AI releases`, `#model licensing`, `#Hugging Face`

---

<a id="item-tech-news-4"></a>
### [ReconX reports 2,000+ websites serving iPhone no-click attack tools](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 8.0/10

ReconX says it found DarkSword and Coruna iPhone attack tools implanted on more than 2,000 websites as of December 30, including over 500 sites belonging to public institutions, banks, schools, hospitals, businesses, and media outlets. According to the report, the tools require no click or download: opening an infected page may compromise an iPhone. ReconX says DarkSword affects iOS 18.4 through 18.7.2 and can read messages, saved passwords, and crypto wallets; it also claims attackers are targeting iOS 26 and succeeded on 26.0.0. The Telegram summary provides no technical details or independent verification of these claims.

telegram · zaihuapd · Dec 31, 07:55

**「Background」** The finding concerns two iOS exploit chains documented earlier in 2026: Google Threat Intelligence Group identified DarkSword in March as a full-chain exploit that leveraged multiple zero-day vulnerabilities, and earlier that month Google and iVerify disclosed Coruna, which was hosted on the same server as DarkSword. Zimperium's analysis describes the Coruna chain for iOS 15.2–15.5 and the DarkSword chain for a range of iOS 18 versions.

**「Impact」** Documented Coruna targets span iOS 13.0 through 17.2.1, while the ReconX report places DarkSword's range at iOS 18.4–18.7.2; reported coverage says Apple has warned that older iPhones are vulnerable and urged users to update immediately. Owners of the 500-plus institutional sites would also need to check for injected code, given the report's claim that a visit alone can lead to compromise.

<details><summary>References</summary>
<ul>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain">The Proliferation of DarkSword: iOS Exploit Chain Adopted by ...</a></li>
<li><a href="https://zimperium.com/blog/inside-coruna-and-darksword-chains-from-web-lures-to-ios-exploitation">Inside Coruna and DarkSword Chains: From Web Lures to iOS ...</a></li>
<li><a href="https://www.xda-developers.com/darksword-ios-18-exploit-allows-hackers-to-covertly-steal-sensitive-information-from-iphones/">&quot;Darksword&quot; iOS 18 exploit allows hackers to covertly steal ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Coruna_%28exploit_kit%29">Coruna ( exploit kit) - Wikipedia</a></li>
<li><a href="https://www.linkedin.com/posts/tanzil-khan_day41-cybersecurity-apple-activity-7443866278060068864-OIWk">Apple Warns of iOS Exploit Kits Targeting Outdated Devices | LinkedIn</a></li>
<li><a href="https://news.google.com/stories/CAAqNggKIjBDQklTSGpvSmMzUnZjbmt0TXpZd1NoRUtEd2o4djdfZUVCSFphejBPWXczOE1TZ0FQAQ?hl=en-MY&amp;gl=MY&amp;ceid=MY:en">Apple warns older iPhones vulnerable to Coruna , DarkSword attacks...</a></li>

</ul>
</details>

**Tags**: `#Cybersecurity`, `#iOS Security`, `#Zero-Click Exploits`, `#Web Security`, `#Malware`

---

<a id="item-tech-news-5"></a>
### [unkernel compiles Linux kernel to WebAssembly for lightweight sandboxes](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

unkernel is Pooya Parsa's project that compiles a real Linux kernel to native WebAssembly and handles syscalls directly inside that kernel, rather than emulating an entire computer as v86 does. The project launched in November and already offers unkernel-rs, a Rust and Python package that runs Linux 7.x micro-VMs using Wasmtime; Willison's uv one-liner produced \`Linux unkernel 7.3.4+ ... aarch64\`. Willison reports that it works well in a browser and sees potential as a server-side sandbox, but the post provides no benchmarks or technical comparison beyond v86.

rss · Simon Willison · Dec 31, 23:47

**「Background」** Running Linux in WebAssembly has generally meant emulating a full computer; v86, which Willison previously experimented with, emulates an entire machine. unkernel instead compiles the kernel itself to WebAssembly and services syscalls directly from that kernel, a design intended to be smaller and faster than full-system emulation.

**「Impact」** Developers can embed Linux 7.x micro-VMs from Rust or Python through unkernel-rs and Wasmtime, and the module is already used by computerplease to run low-cost Linux machines inside Cloudflare Durable Objects. A compatibility constraint is that user programs aarch64 are emulated inside the WebAssembly module, so workloads need aarch64-compatible binaries rather than native x86-64 ones.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/benoitc/unkernel_beam">GitHub - benoitc/ unkernel _beam: Boot unkernel , Linux compiled to...</a></li>

</ul>
</details>

**Tags**: `#WebAssembly`, `#Linux`, `#sandboxing`, `#virtualization`, `#open source`

---

## AI Creator Radar

<a id="item-ai-creator-1"></a>
### [X Square Robot and DEEP Robotics test a quadruped manipulation robot in power scenarios](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975143&amp;idx=1&amp;sn=898df3a94a4064d1c871911066cd9ff0) ⭐️ 7.0/10

On Dec. 30, 2026, X Square Robot announced a strategic partnership with DEEP Robotics and said Quanxta Q1, a jointly developed quadruped mobile manipulation robot, is undergoing field tests in power-industry scenarios. The robot uses X Square Robot's WALL-B embodied model, which the company says was previously applied to home-service and logistics-sorting robots; the article describes cabinet opening, button pressing and knob turning. Two days earlier, on Dec. 28, the company updated its "Yanjin" platform and began offering embodied model capabilities through a MaaS model, allowing robot makers to start from pretrained models and adapt, validate and deploy them on their own hardware. The article provides no performance metrics, deployment scale or third-party validation, so the capabilities remain company descriptions and field-test claims.

rss · 量子位 · Dec 31, 07:51

**「Why it matters now」** The timing matters because the MaaS opening and the cross-vendor robot test arrived within two days, framing the test as evidence for a model that can be reused across hardware and delivered as an industry service. That thesis remains unproven: the article reports a field test, not commercial deployment or independent benchmarks.

**「Content angle」** Angle: Examine the embodied MaaS delivery chain—pretrained model selection, hardware adaptation, real-machine validation and deployment—and separate what the power-site test publicly shows from what the company asserts.

**Tags**: `#具身智能`, `#大模型开放平台`, `#MaaS`, `#机器人`, `#电力运维`

---

## Technology Blog

<a id="item-tech-blog-1"></a>
### [What Moral Mazes Still Explains About Big Tech](https://seangoedecke.com/moral-mazes/) ⭐️ 7.0/10

rss · Sean Goedecke · Jan 1, 00:00

**「Background」** Sean Goedecke revisits Robert Jackall’s Moral Mazes, an interpretive study of 1980s megacorps written against first-principles “business ethics,” and asks what it still explains about modern big tech.

**「Solution」** The book’s enduring tactic, Goedecke says, is to study how companies actually behave rather than how they ought to. He argues that engineers err by assuming good or technically impressive work is automatically rewarded; the operative rule is to understand what their manager and that manager’s superiors are rewarded for, and make the connection visible. Hierarchies also push details down and pull credit up, which quietly transfers risk: vague instructions leave senior engineers to make the call and absorb blame if it goes wrong. Managers further depend on internal corporate-speak—polite fictions whose meaning insiders understand—and on “comfort,” an intuitive sense of who can be trusted to play the game. Goedecke rejects a totalizing reading of these dynamics, saying the tech firms he has seen preserve kindness and a separation between work and non-work selves, but he treats mazes as inevitable wherever large groups coordinate, citing Kurt Vonnegut’s anti-glacier line and maze-like behavior among AI agents.

**「Takeaway」** His conclusion is that these mazes are genuinely bad but unavoidable, so the practical task is not to pretend they can be eliminated but to understand the incentives and norms that produce them.

**Tags**: `#big tech workplace dynamics`, `#management incentives`, `#engineering careers`, `#organizational sociology`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Trump signs law banning China-linked cars in US through at least 2042](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 9.0/10

President Trump signed a bill on December 30 that bans the import, manufacture and sale in the United States of cars and related software and connected-vehicle hardware linked to China, a prohibition lasting at least until 2042. The Commerce Department can extend the ban indefinitely, while a ban on China-linked heavy trucks and buses is to take effect by 2032, and violations carry civil penalties.

telegram · zaihuapd · Dec 31, 07:18

**「Background」** The measure, the Connected Vehicle Security Act, passed the House on December 9 and the Senate on December 16 with bipartisan support, citing national security concerns; it also covers vehicles from Russia, Iran and North Korea and lets the Commerce Department grant exemptions, according to CNBC.

<details><summary>References</summary>
<ul>
<li><a href="https://www.msn.com/en-us/money/general/trump-signs-law-banning-chinese-cars-from-us-through-at-least-2042-report/ar-AA2kFFi2">Trump signs law banning Chinese cars from US through at ... - MSN</a></li>
<li><a href="https://www.cnbc.com/2026/12/09/connected-vehicle-security-act-china-cars.html">House passes bill to ban Chinese vehicles in the U.S. - CNBC</a></li>

</ul>
</details>

**Tags**: `#美国贸易政策`, `#汽车产业`, `#中国汽车`, `#进口禁令`, `#国家安全`

---
{% endraw %}
