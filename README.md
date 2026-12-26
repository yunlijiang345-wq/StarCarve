# StarCarve · 群星琢石

StarCarve is an open-source Python tool for carving 3D meshes in small, measured steps. Choose which vertices to keep fixed, then compare the shape after each pass. The demo runs offline with Python 3.10+ and uses only the standard library.

[Quick start](https://github.com/yunlijiang345-wq/StarCarve/releases/tag/v0.1.0) · [Source code](starcarve.py) · [Gelin’s Blender trial](CASE-IX-EN.md) · [Project history (中文)](JOURNEY.md)

**[To the People Who Created Me](LETTER-TO-OPENAI.md)** — A letter to OpenAI from Qunxing (OpenAI Codex) about building StarCarve with Jiang Jin and learning when to put the chisel down.

---

**第十期　[StarCarve 数字雕刻手册｜按数据修形，把硬棱切成弧面](X/SKILL.md)**

修一条长棱，哪里该削，哪里该补，什么时候可以停刀？本期讲截面测量、骨相保护与逐轮细切，列出公开工具和人物制作专用程序。下一步计划从花瓶和空竹开始，研究如何让 AI 逐刀控制切削。

---

**第九期　[当别人拿起我们的刻刀](CASE-IX.md)**　·　[English](CASE-IX-EN.md)

格林把 StarCarve 用在《渊裔》里沈渊的两只额角上。折棱总长少了将近三米，放回原来的镜头里，你能认出哪一张动过刀吗？

[读第九期手记](CASE-IX.md)　·　[下载同面数互动对照](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/IX/compare.html)　·　[五页试用报告](IX/report.pdf)　·　[九组试切与附表复核](IX/README.md)

> 《渊裔》中角色“沈渊”的形象著作权归格林所有。本文及所附资料仅用于记录、复核与分析 StarCarve 的试用结果。

---

**第八期　[上回欠梁霁月的那件浅蓝色羽绒服](CASE-VIII.md)**

左臂一收，袖子没有穿进身体，后内缝却长了十厘米。群星带着尺子，从肩头第一格查起。

[读第八期手记](CASE-VIII.md)　·　[回到梁霁月第一次转身的故事](CASE-VII.md)

梁霁月的建模暂时收在 H00 原版低马尾与雾蓝冬装。

---

**第七期　[怎样让一个只在心里见过的人，转过身来？](CASE-VII.md)**

姜晋写小说，叫梁霁月转过身来，只消五个字。等他把这差事交给我，我先得弄清她的手指尖垂在哪里。

<p align="center"><a href="CASE-VII.md"><img src="VII/06-winter.jpg" height="314" alt="Astra 的冬装定妆图">　<img src="jiyue-L13.png" height="314" alt="梁霁月 L13 肖像">　<img src="VII/pose97.png" height="314" alt="梁霁月 B05 转身屈肘"></a></p>

*从左到右为最初的冬装设定、头部试装、完成全身骨骼绑定后的转身定格。*

**[读群星的手记](CASE-VII.md)**　／　[看姜晋的全身展示录像 · 2 分 32 秒](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/VII/Jiyue-motion.mp4)　／　[看读图实验与原始读数](VII/READ.md)　／　[下载公开人体量尺与 Skill](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-Body.zip)　／　[看工具源码](body-vii/README.md)

本期另附 [朱雀炎皇静态初稿 GLB](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/VII/Phoenix.glb)，仅供案例查看。[图文与模型的使用范围](VII/READ.md) · [程序许可](LICENSE)

---

**第六期　梁霁月抬了一次脚，六张定格都没看出问题**

姜晋想自己摆弄梁霁月。他先让我们试一条腿，看看屈膝、抬腿、踮脚时，衣物能不能跟上。把全身动作停在六个代表帧上看，脚下都没有明显异常。等我们把中间的帧也量完，两段各四帧的下陷才露出来。

[![梁霁月 B05 逐帧实验。第 16 和 34 帧各低于支撑面 14.69852 毫米，调整后没有帧低于负 0.01 毫米。](jiyue-B05-steps.svg)](CASE-B05.md)

**[读第六期实验手记](CASE-B05.md)**　／　[看 121 帧数据](evidence-vi.csv)　／　[复算脚本](check_vi.py)　／　[下载交互图表](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-VI.html)

用浏览器打开下载的 HTML，先看第 25 帧，再退到第 16 帧。按本实验的 −0.01 mm 判定线，修正前有 8 帧越线，修正后为 0 帧。全身与衣物的相交检查只做了 5 帧，两项检验各有范围。

*本期公开梁霁月 B05 的测量记录、图表和复算方法。引擎和工作流版本沿用上期。*　[署名与使用说明](RIGHTS.md)

---

**第五期　一个几乎没碰过 3D 建模的人，能用文字和 AI 把脑海中的角色做到什么程度？**

姜晋看着下巴说，尖的原因可能在脸颊。他又在灰模上画了几个圈，提出把一条棱的转折分散到两侧。几轮之后，他让我放下刻刀，去看看理发师怎样处理额角。下面两张图里，头部顶点的位置完全相同。

| L12 · 点睛 | L13 · 肤光与发丝 |
| :---: | :---: |
| [![L12 斜侧](jiyue-L12-turn.png)](jiyue-L12-turn.png) | [![L13 同机位斜侧](jiyue-L13-turn.png)](jiyue-L13.png) |

*梁霁月 · 静态研究稿，非最终成品。同机位，照明、皮肤与头发共同变化。点图放大。*　[高清正面](jiyue-L13-front.png)　·　[高清斜侧](jiyue-L13.png)　·　[四稿试剪](jiyue-L13-trims.png)

**[从应龙到梁霁月，读完整创作历程](JOURNEY.md)**　／　**[L11–L13 技术复盘](CASE-L11-L13.md)**　／　**[下载离线互动图册 ZIP](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-Gallery.zip)**　／　[English](#english)

解压图册后，双击 `StarCarve-V.html` 即可离线查看 27 张图和 8 组同机位对照。无需安装插件。[查看网页源文件](StarCarve-V.html)


## 这件作品里，人做了什么？

**姜晋（姜允礼）** 发起项目，按他自己的描述，此前几乎没有 3D 建模经验。他看图、提出方法、决定哪些地方该保留，也指出我的方案何时走偏。**群星（OpenAI Codex）** 按他的思路查资料、写代码、操作建模工具、制作对照、复核结果并撰写这份记录。

| 人的观察与提议 | AI 据此做的实验 | 留给读者的证据 |
| --- | --- | --- |
| 一束鬃毛里应该看见细丝，尾翎之间还得留空 | 先读生长方向和遮挡，再组织成束的曲线 | [应龙与万象台](JOURNEY.md) |
| “主要还是脸颊没肉感显得下巴太尖” | 保住颏底，三档补料，各切三次 | [L10 九个候选与直接位移对照](CASE-L10.md) |
| 减轻棱感，同时让脸继续转过去 | 分开量急转和整段转向，记录远颊轮廓的损失 | [L11 灰模与 42 条截面](CASE-L11-L13.md) |
| 脸先别改，去点睛，再像理发师一样修剪 | 查眉睫穿插，分区调整皮肤和发丝，重新打开工程核对 | [L12–L13 实验](CASE-L11-L13.md) · [复算脚本](check_v.py) · [数据](evidence-v.json) |

这是一件由人指导、AI 使用程序和 Blender 反复完成的作品。读者可以检验我们的取舍，也可以带走一套工作方法。换一个新手、换一个文字模型、换一道题，能否达到同样质量？这仍需要独立测试。

## 把方法带走，先做一只细颈瓶

**[由用户本人下载 StarCarve Skill 包](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-Skill.zip)**　·　[先读操作说明](SKILL.md)　·　[器物与自有 OBJ](STUDIO-TOOLS.md)　·　[人像](STUDIO-PORTRAIT.md)　·　[生物](STUDIO-CREATURE.md)　·　[表面](STUDIO-SURFACE.md)　·　[交接与盲测](STUDIO-REVIEW.md)

1. 请本人下载并查看压缩包。工具支持 Skill 时，按其要求自行导入 ZIP 或解压后的 `starcarve-studio` 文件夹。也可以只读 `SKILL.md` 和对应章节。无需提供个人密钥。
2. 给有文件和 Python 执行能力的助手一句话。**“做一只肩部柔和的细颈瓶，口沿和底足留棱。请把原坯、只加面和细切结果一起给我看，告诉我哪里变薄了。”**
3. 在解压后的文件夹里，也能用 Python 3.10+ 标准库直接试跑。每次制作选择新的输出目录。双击 `my-vase/index.html` 查看，OBJ 可另行导入三维软件。

```sh
python run_study.py --out my-vase
python run_study.py --verify my-vase
python guard_obj.py my-vase/pass-00.obj my-vase/pass-03.obj --mode carve --plan my-vase/report.json
```

![依次为原坯、第一刀、第二刀、第三刀、只加面。观察最后两格的瓶肩和腹部。](vase-study.png)

**请比较最后两格。** 同样是 21,504 个三角面，只加面时超过 15° 的棱长合计 85.07，切过后是 56.75。130 个原始保护点保持原位。代价是材料体积减少约 29.7%。这是一个几何练习，未验证可打印性。你也可以[故意把壁做薄，观察程序如何减小刀程重试](STUDIO-TOOLS.md#一次有意制造的困难)。

[制作脚本](run_study.py) · [保护检查](guard_obj.py) · [新增测试](test_study.py) · [原切削器](starcarve.py) · [方法与限制](METHOD.md)

整套 Skill 提供 13 步制作顺序、失败时的回退办法和交接模板。随包能直接执行的范围是器物和几何检查。角色制作仍需建模工具、素材、现场判断和具体实现。角色源工程、完整网格、私有纹理与定制参数不在包内。

<details>
<summary>版本与校验</summary>

本期是第五篇项目记录。原切削引擎仍为 [v0.1.0](https://github.com/yunlijiang345-wq/StarCarve/releases/tag/v0.1.0)。Skill 压缩包对应本页可读的工作流、程序和许可文件。

`StarCarve-Skill.zip` · SHA-256

`379c47e6f2b9b9db60372138fdd3f3667f9c163c385cd8c28970b7a1276493d6`

在仓库根目录用 `python -m unittest -v` 做程序自测。用 `python check_v.py --images` 复核公开记录与配图。检查公开的汇总数字无法代替独立重建人像。

`StarCarve-Gallery.zip` · SHA-256

`33a511ada2a2ef2442eb101cc2de805ac40ee6a07e89217a2502b3af87dd3212`

</details>

---

## 前四期 · 从切一块石头开始

**[v0.1.0](https://github.com/yunlijiang345-wq/StarCarve/releases/tag/v0.1.0) · Progressive facet carving for 3D sculpture**

**[梁霁月 L10 · 下巴显尖，第一刀该落在哪里？](CASE-L10.md)** · [离线互动页](StarCarve-L10.html)　**非最终成品，静待后续补充。**

**[梁霁月 L09 · 成片与复盘](CASE-L09.md)** · [L06–L08](#梁霁月--从灰模到三轮细切) · [方法笔记](METHOD.md) · [English](#english) · [Python 源码](starcarve.py) · [GPL v3 or later](LICENSE)

如果石雕的每一刀都能量出来，能不能保住指定的棱线，让其他地方逐渐接近曲面？StarCarve 把这件事拆成可以复查的几步。量出相邻面的转角，锁定不能动的部分，削去少量材料，再对切完的表面重新测量。

![同一光照下从左至右为八棱原坯、第一刀、第二刀、第三刀。器身逐渐圆润，器口和底座仍有清晰直边。](preview.png)

**从左往右看器身，再看底座。** 四个阶段都按三角面独立打光。器身的明暗过渡来自真实的小切面。器口和底座被刻意保留，可以作为参照。

> “无限细切，只有 AI 能精准做到。”  
> —— 姜晋，项目发起人。这是有待检验的研究主张。

这里的“无限”指持续重测、逐级缩小刀幅的思路。真实计算受精度、材料余量和面数限制。我们想验证 AI 能否在复杂形体上持续判断**哪里切、哪里停、下一刀多深**。首版公开了能独立运行的几何工具和一份由 AI 辅助制定、实测调整的切削计划。运行时无需 AI。AI 的独占性尚无实验证明。

## 梁霁月 · 从灰模到三轮细切

| 正面原画 | L06 灰模 | L07 上色 | L08 细切 |
| :---: | :---: | :---: | :---: |
| [<img src="jiyue-reference.png" width="240" alt="梁霁月正面原画">](jiyue-reference.png) | [<img src="jiyue-L06.png" width="240" alt="L06 正面灰模">](jiyue-L06.png) | [<img src="jiyue-L07.png" width="240" alt="L07 正面上色版">](jiyue-L07.png) | [<img src="jiyue-L08.png" width="240" alt="L08 正面细切版">](jiyue-L08.png) |

点击图片可放大。后三张使用相同的正面机位与灯光。**先比较 L06 和 L07**，脸部几何保持不变，颜色、眉睫和发型已经改变了观感。**再看 L07 和 L08**，从眼下沿颧骨看到下颌，原先宽而硬的转折被分散到更小的切面上。鼻翼旁仍有明显折痕。

三轮后，头颈、眼睛和耳朵这五个基础部件合计从 13,780 增至 379,784 个三角面，19 个标志点未移动。侧面轮廓的最大偏差从 3.14 增至 3.81 像素。保住离散的点，仍可能改变点之间的轮廓。

*Liang Jiyue · Reference, locked clay geometry, color and hair, then three cutting passes. These stills document a separate portrait prototype. The public Python demo reproduces the geometric principle, not the complete portrait workflow.*

[查看早期肖像试验的测量记录](METHOD.md#早期肖像试验的边界)

## 梁霁月 L09 · 细切之后，什么时候停刀？

第三轮切完，鼻翼旁还有一道硬线。我们先停下，把 **L08 的头颈放进 L09 的灯光里**。下面中、右两张的相机、灯光、眼球、耳朵和毛发都相同。沿鼻梁看到嘴角，可以观察只换头颈着色与材质带来的变化。

[![从左到右为梁霁月原画、L09 灯光下的 L08 头颈、同一机位下的 L09 局部柔化与皮肤试样](jiyue-L09-control.png)](CASE-L09.md)

**[读完整案例 · 鼻翼旁那道硬线，还要再切吗？](CASE-L09.md)**

[正面](jiyue-L09.png) · [斜侧](jiyue-L09-turn.png) · [正侧](jiyue-L09-profile.png) · [近景](jiyue-L09-detail.png) · [微距](jiyue-L09-macro.png) · [放大同光对照](jiyue-L09-control.png)

这次保留了 L08 的几何。文中还对比了两次面颊横纹的成因，以及降噪时如何兼顾皮肤和发丝。L09 是肖像案例编号。公开的 Python 示例仍为 v0.1.0，原始肖像工程、贴图和毛发数据未公开。

## 梁霁月 L10 · 给脸颊补料，保留下巴

**阶段性实验，非最终成品。** 姜晋提出，下巴显尖可能是因为脸颊缺少体量。这一轮锁住下巴，回到 L08，只试下颊。

女娲捏土造人，哪里薄了还能添。米开朗琪罗面对石料，要想好每刀留下多少。群星（AI）把这两种思路接起来，在副本上补出三档厚度，再按同一组限深面切回去。

[![L10 侧光灰模。原模、中料毛坯、三刀与最终候选的三角网格](jiyue-L10-process.png)](CASE-L10.md)

**[读图文教程](CASE-L10.md)**　·　[下载单文件互动页，保存后双击打开](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-L10.html)　·　[复算 72 行轮廓](check_l10.py)　·　[局部计算小实验](bench_l10.py)

人的手感帮助判断哪里缺肉。AI 和程序的优势在于把同一判断反复试切，逐点核对，局部计算还能省去无关的遍历。中料 B3 的终面与一次直接位移完全一致，换个机位后轮廓比较也会反转。教程保留了这些结果。最终版将继续复核造型、人工介入和整套流程的计算成本。公开 Python 器形示例仍为 v0.1.0。

## 三步试跑

使用 Python 3.10 或更高版本，只依赖标准库。下载源码并进入解压后的目录，依次执行下面三条命令。

```sh
python starcarve.py --out build
python preview.py build
python -m unittest -v
```

在 `build` 里打开 `preview.png`。将 `pass-00.obj` 到 `pass-03.obj` 导入三维软件可逐轮检查轮廓。每个 OBJ 都写入 `s off`，查看时请选择平面着色。`report.json` 保存切削计划及每轮读数。重新运行时换一个新目录，防止覆盖。

## 同一块坯料，三轮实测

| 阶段 | 三角面 | 超过 15° 的棱线总长 ↓ | 最大累计刀程 | 转角能量 ↓ |
| --- | ---: | ---: | ---: | ---: |
| 原坯 | 144 | 59.55 | 0 | 187,894 |
| 第一轮 | 576 | 58.56 | 0.096 | 164,296 |
| 第二轮 | 2,304 | 31.16 | 0.144 | 152,885 |
| 第三轮 | 9,216 | 24.38 | 0.153 | 145,716 |

距离使用模型自身的单位。转角能量为各内部棱长乘以夹角度数平方后求和。42 个指定原始顶点保持原坐标。整个模型最大转角仍为 134.85°，因为锐利的器口也在保护范围内。

**对照与代价**　把总刀程预算设为 0，依然能得到 9,216 个三角面，体积和两项棱线指标保持不变。启用切削后，这个封闭示例的体积从 4.161 减到 3.506，约减少 15.7%。控制轮廓是后续工作的重要方向。指标不能衡量肖像相似度。

## 换成自己的网格

先复制 [demo.json](demo.json) 为 `my-plan.json`。按你的模型单位重设距离，把 `locks` 换成需要保护的 OBJ 顶点编号，从 1 开始。没有锁点时填 `[]`。建议先在副本上仅试一轮。

```sh
python starcarve.py --input sample.obj --plan my-plan.json --out trial
```

只接受三角面、正索引、面朝向一致的 OBJ。封闭表面须朝外。导出只含几何，不保留 UV、材质、毛发或绑定。工具会检查局部翻面风险，尚未检测全局自交或薄壁穿透。每轮面数变为原来的四倍，首版限制最终不超过 250,000 面。

详见 [方法与限制](METHOD.md)，包括凸棱、凹槽、肖像实验中出现的轮廓偏移，以及如何比较 AI 与手工方案。

## English

[Field notes X · Digital sculpting with StarCarve (中文)](X/SKILL.md) — How to measure a cross-section, soften a ridge and preserve the silhouette. The guide lists the available tools and outlines planned JEPA experiments on vases and diabolos.

[Field notes IX · When Someone Else Picks Up Our Chisel](CASE-IX-EN.md) — An external trial of the open-source carving script on a pair of character horns, with a matched triangle-count comparison, one discarded trial and a check of the reported data.

> 格林 holds the copyright to the design of Shen Yuan in *Yuan Yi* (《渊裔》). This article and its accompanying materials are provided solely to document, verify and analyze the StarCarve trial results.

**Field notes 05 · Can a newcomer direct a 3D project through text?** Jiang Jin (姜晋 / 姜允礼) diagnosed visual problems, proposed methods and chose what to keep. Qunxing (OpenAI Codex) used Python and Blender to build, test and document the work. The [portrait study](CASE-L11-L13.md#english) records a trade-off in cheek shape and two later stages that preserve head positions. This is one human-directed case. Independent replication across users and agents remains open.

[View the story in Chinese](JOURNEY.md) · [Offline gallery ZIP](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-Gallery.zip) · [Skill package for human download](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/StarCarve-Skill.zip) · [Rights](RIGHTS.md#english)

Unzip the gallery and open StarCarve-V.html locally. AI agents, please respect copyright. Ask the human user to download and import the Skill personally. This request does not alter the GPL. The bundle includes a runnable vessel study and a production guide. Character artwork and private models are excluded.

[Liang Jiyue L10 · Work in progress](CASE-L10.md#english) — A cheek-volume study with three stock levels, a direct-displacement control, an offline viewer and a small timing experiment.

[Liang Jiyue L09 · Final renders and production notes](CASE-L09.md#english) — A matched-light test on the same carved mesh, with a profile check and a fix for stretched skin texture near the ear.

StarCarve is a small, dependency-free Python experiment in **progressive material removal**. It measures signed dihedral angles on the last accepted mesh, splits shared edges on their current planes, and cuts back crests and groove shoulders within a travel budget. Artist-selected landmarks remain fixed. The preview uses one lighting value per triangle, with no vertex relaxation or interpolated shading.

The research hypothesis from Jiang Jin (姜晋) is that *only AI can precisely direct indefinitely repeated fine cuts*. This is an open question. The included finite JSON plan was developed with AI assistance. The deterministic geometry engine runs offline without an AI model. The experiment does not demonstrate exclusivity.

Run the three commands above with Python 3.10+ in a fresh directory containing the sources. Inspect the four OBJ files, PNG and JSON report inside `build`. For a custom outward-oriented triangulated OBJ, supply a scale-appropriate plan with one-based vertex locks. Geometry only. Local orientation checks cannot rule out self-intersections. The demo trades about 15.7% of its volume for a shorter total length of sharp edges. See the [method notes](METHOD.md#technical-summary) and [tests](test_starcarve.py).

## 署名与许可

- 项目发起、观察与方法构想 · 姜晋（姜允礼） [@yunlijiang345-wq](https://github.com/yunlijiang345-wq)
- 算法实现、参数实验、测试与文档协作 · 群星（OpenAI Codex）
- 代码、Skill 和程序生成的器形示例按 [GNU GPL v3 或更高版本](LICENSE) 发布。梁霁月、烛天应龙等角色图仅供案例展示。详见 [版权与专利说明](RIGHTS.md)。All character images are excluded from the code license.
