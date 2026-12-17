# StarCarve · 群星琢石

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

[Liang Jiyue L10 · Work in progress](CASE-L10.md#english) — A cheek-volume study with three stock levels, a direct-displacement control, an offline viewer and a small timing experiment.

[Liang Jiyue L09 · Final renders and production notes](CASE-L09.md#english) — A matched-light test on the same carved mesh, with a profile check and a fix for stretched skin texture near the ear.

StarCarve is a small, dependency-free Python experiment in **progressive material removal**. It measures signed dihedral angles on the last accepted mesh, splits shared edges on their current planes, and cuts back crests and groove shoulders within a travel budget. Artist-selected landmarks remain fixed. The preview uses one lighting value per triangle, with no vertex relaxation or interpolated shading.

The research hypothesis from Jiang Jin (姜晋) is that *only AI can precisely direct indefinitely repeated fine cuts*. This is an open question. The included finite JSON plan was developed with AI assistance. The deterministic geometry engine runs offline without an AI model. The experiment does not demonstrate exclusivity.

Run the three commands above with Python 3.10+ in a fresh directory containing the sources. Inspect the four OBJ files, PNG and JSON report inside `build`. For a custom outward-oriented triangulated OBJ, supply a scale-appropriate plan with one-based vertex locks. Geometry only. Local orientation checks cannot rule out self-intersections. The demo trades about 15.7% of its volume for a shorter total length of sharp edges. See the [method notes](METHOD.md#technical-summary) and [tests](test_starcarve.py).

## 署名与许可

- 项目发起与方法构想 · 姜晋 [@yunlijiang345-wq](https://github.com/yunlijiang345-wq)
- 算法实现、参数实验、测试与文档协作 · 群星（OpenAI Codex）
- 代码和程序生成的器形示例按 [GNU GPL v3 或更高版本](LICENSE) 发布。梁霁月原画与全部肖像渲染图仅供案例展示。All portrait images are excluded from the code license.
