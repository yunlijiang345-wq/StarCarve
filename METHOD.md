# 每一刀都可复查 · Method notes

[返回首页](README.md) · [Technical summary](#technical-summary)

姜晋提出一种工作顺序。先像切石头一样建立大面，确认轮廓和关键点，再用更小的切面分担原先集中在一条棱上的转角。每轮把结果当作下一块坯料。保留平面着色，直到几何本身能经受不同方向的光线检验。

## 先把判断和执行分开

判断一条棱是否值得保留需要知道创作意图。在示例里，八边形器口和底座是设计特征，器身的八条硬折线才是削切目标。换成肖像，眼睑接触线、鼻孔边缘、唇缝和下颌线也需要不同的处理。只按夹角排序会误伤这些结构。

人或 AI 可以提出 [JSON 计划](demo.json)。执行器只接受数字、顶点列表和轮次参数，无需联网或调用模型。示例的 42 个锁点是原始 OBJ 的第 1 至 24、57 至 74 号顶点。所有原始顶点在后续轮次保持编号。

| 参数 | 作用 | 设定建议 |
| --- | --- | --- |
| `budget` | 全程累计刀程上限 | 用模型单位表示。设为 0 可检查纯增面效果 |
| `locks` | 禁止移动的输入顶点 | JSON 从 1 开始，Python 的 `prepare` 从 0 开始 |
| `reach` | 一条棱能影响的周围距离 | 观察邻近的小结构，避免一次跨越多个转折 |
| `depth` | 单轮最大进刀量 | 小于局部可用余量，首轮试切后再定下一轮 |
| `min_degrees` | 忽略微小转角的阈值 | 默认 1°。大于或等于 150° 的折边不主动发起切削 |
| `shoulder` | 凹槽两侧的削切系数 | 范围 0 至 2。设为 0 时仍保留槽底抑制项 |

## 一轮切削

1. **重测。** 对共享边按第一张面的绕序取单位方向 `e`，两侧外法向为 `u, v`。签名转角为 `θ = atan2((u × v) · e, u · v)`。凸棱为正，凹槽为负。边界边不发起切削，边界点仍可能受邻棱影响，需要保护时显式锁定。
2. **布点。** 每条边只插入一个共享中点。每个三角面原位拆成四片，旧顶点此时不动。中点继承两端预算和累计刀程的算术平均值。由此锁定边保持锁定，连接自由顶点的边留出过渡。
3. **限定作用范围。** 从每条有效棱出发，在网格邻接关系中寻找距线段小于刀幅的采样点。令 `t` 为点到线段距离除以刀幅。将棱投影到以采样点为中心、长度为两倍刀幅的轴向区间，用覆盖比例为这条棱加权。对朝向不合的点跳过该次贡献。
4. **算刀程。** 每条棱贡献为 `reach × tan(|θ| / 2) × 覆盖比例 × 形状权重`。凸棱权重为 `0.5(1−t)²`，凹槽权重为 `(1−t)² [shoulder × t − 0.4(1−t)]`。凹槽中心的负项抵消周围的削切需求。所有贡献相加后下限为零，所以孤立凹槽只削两侧。多条棱交汇处若槽底绝对不能动，仍须显式锁定。
5. **落刀。** 按局部预算占最大预算的比例衰减需求和单步上限，再截断到剩余预算。沿角度加权的局部外法向反向移动。方向若和任一相邻面法向点积不超过 0.1，该点停刀。刀轴只决定进刀方向，不导出为顶点法线。
6. **复核。** 若新面的法向与旧面的点积低于 0.5，或投影面积低于原子面面积的 10%，将相关点的本轮刀程减半后重试。最多检查 20 次，失败则报错。每轮核对锁点，写出独立 OBJ 和测量结果。

这些权重和阈值是实验选择。向内移动是局部约束，不保证新网格整体包含于旧网格内部。在薄片、紧邻的不同部件和高曲率区，仍需另查碰撞、壁厚、轮廓和自交。

## 复现实验和失败案例

- **只增面。** 在计划副本里把 `budget` 改成 0。运行 `python starcarve.py --plan control.json --out control`，其中 `control.json` 为修改后的副本。对照 `report.json`。三角面增加，几何形状不变。
- **保护范围太窄。** 示例设计早期曾只锁住顶、底两圈和两个中心点。邻接区域仍能过度削切，最大折角从约 135° 升至约 175°。后来扩大保护带、停止由全锁定边发起切削、调整凹槽响应和刀幅。多项参数一起改变，无法把改善单独归因给其中一项。
- **验证代价。** 对封闭且朝外的三角网格，用各三角面与原点构成的有向四面体体积求和。可在源码目录执行下方命令。两个数依次对应原坯和末轮。

```sh
python -c "from pathlib import Path; from starcarve import read_obj; from test_starcarve import volume; print([volume(read_obj(Path('build')/f'pass-{k:02}.obj')) for k in (0,3)])"
```

### 早期肖像试验的边界

独立制作原型曾对同一头部的灰模和上色版共用一套几何。它使用分区刀程、局部加密和属性转移，和本仓库可运行的教学内核有差异。下列是历史记录的汇总，未附私人素材，无法用本示例复现。

| 测量 | 原坯 | 三轮后 |
| --- | ---: | ---: |
| 合计三角面数 | 13,780 | 379,784 |
| 颧区夹角超过 15° 的棱线总长，工作尺度 mm | 290.39 | 36.14 |
| 侧面 27 个手工样本的绝对偏差中位数，px | 0.636 | 0.869 |
| 同组最大绝对偏差，px | 3.144 | 3.807 |

19 个指定标志点保持原坐标，但点与点之间的轮廓仍然会漂移。部分测量点也参与了建模，两个版本共用几何，不能作为两组独立证据。这个观察促使我们把轮廓偏差与棱线变化同时列入评估。

### L09 如何区分几何和着色

[梁霁月 L09 · 成片与复盘](CASE-L09.md)沿用了三轮细切后的几何。我们先在相同机位和灯光下只切换平面着色与普通平滑，再在最终场景中换回旧的头颈着色和材质。两组各自控制变量，跨组时布光和取景有变化。

[同光三图](jiyue-L09-control.png)的中、右两张共用相机、灯光、眼球、耳朵、毛发和降噪设置。通过这组比较可以判断头颈着色与材质合在一起的作用。轮廓是否准确仍需单独测量。局部法线、皮肤纹理和降噪属于肖像渲染阶段，未加入本仓库的几何内核。

## 怎样检验 AI 的作用

用相同输入、保护点、面数上限和体积损失上限，分别交给固定规则、人工规划和 AI 辅助规划。预留未参与规划的侧面轮廓，记录每一轮的偏差、突出棱线总长、穿插次数和人工修正时间。任何方法超出约束都记为失败。若固定规则或人工也能稳定达到同等精度，就应修正“只有 AI”的主张。当前开源版尚未完成这组对照。

## Technical summary

Each pass measures signed dihedrals on the previous surface. One midpoint per shared edge yields four coplanar children per parent. A connected capsule around each active edge selects nearby samples. A positive ridge kernel and a signed shoulder kernel contribute to a nonnegative inward travel request. A per-pass cap, an inherited cumulative travel limit and a local face-orientation guard constrain the move. Explicit locks take precedence.

Use model-space distances. Set `budget` to zero for the split-only control. The energy is the sum of interior edge lengths times squared unsigned bends in degrees. It is sensitive to scale and tessellation. Check the silhouette, volume and contacts separately. The public demo uses uniform splitting and exports geometry only. The earlier portrait metrics above describe an unpublished, adaptive prototype. They are not reproducible with the demo.

To assess the AI hypothesis, compare rules, human plans and AI-assisted plans on held-out shapes with equal limits on triangles and volume loss. Record errors on unseen profiles, collisions and manual correction time. No such comparative finding is claimed here.

## 相关工作 · Related work

[libigl 的 upsample](https://github.com/libigl/libigl/blob/main/include/igl/upsample.h) 展示了保持原顶点位置的网格加密。[Blender 的 BMesh bevel](https://github.com/blender/blender/blob/main/source/blender/bmesh/tools/bmesh_bevel.cc) 提供成熟的倒角实现。两者可作为理解加密与倒角的参照。本示例由独立 Python 代码实现，没有引入这两个库。
