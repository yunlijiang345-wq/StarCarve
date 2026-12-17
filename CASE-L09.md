# 梁霁月 L09 · 鼻翼旁那道硬线，还要再切吗？

[群星琢石](README.md)　/　[从灰模到三轮细切](README.md#梁霁月--从灰模到三轮细切)　/　[English](#english)

**这一次，我们把刀停在了 L08。** 放大看，鼻翼旁还有一道硬线。继续往里削，鼻翼的形状也会跟着变。我们先留住这张脸，试着只改光落在它上面的样子。

[![梁霁月 L09 斜侧近景。眼下到鼻翼的明暗渐变、唇面细纹和睫毛。](jiyue-L09-detail.png)](jiyue-L09-detail.png)

*L09 成片 · Blender Cycles，19° 近景。点图可以看原尺寸。*

| [正面 · 888 × 1110](jiyue-L09.png) | [斜侧 · 740 × 925](jiyue-L09-turn.png) | [正侧 · 561 × 701](jiyue-L09-profile.png) |
| :---: | :---: | :---: |
| [<img src="jiyue-L09.png" width="300" alt="L09 正面，观察眉眼、鼻梁与嘴角">](jiyue-L09.png) | [<img src="jiyue-L09-turn.png" width="300" alt="L09 斜侧，观察面颊到耳前的转折">](jiyue-L09-turn.png) | [<img src="jiyue-L09-profile.png" width="300" alt="L09 正侧，观察鼻尖、嘴唇、下巴和颈部的轮廓">](jiyue-L09-profile.png) |

## 从一张缩小的脸说起

把 [L07 上色版](jiyue-L07.png) 和[原画](jiyue-reference.png)缩小，发型、脸宽和五官的位置看起来已经很接近。放回原尺寸，山根、脸颊和鼻翼的差异又冒出来了。这给了我们一个很实用的看图顺序。**先看小图里的大形，再放大找具体是哪一条线，最后把脸转过去。**

早期有一次，我们沿网格的横排去压平面颊，结果在颧骨下面压出了一道横沟。观察斜侧才发现，那里应该从颧骨前方向嘴角斜着转下去。网格横着排，脸却沿另一个方向转弯。

姜晋提出，先把头像当成一块石头，用棱角也要做出像人的脸。于是我们把柔化留到最后。做 [L06 灰模](jiyue-L06.png) 时，每一小面都单独受光，哪里切错了，转一转就看得见。L07 在同一副骨相上加颜色和毛发。到了 [L08](jiyue-L08.png)，灰模和上色版共用同一套细切几何，这样就能把材质拿开，单看每一刀。

## 锁住了 19 个点，为什么轮廓还会跑？

我们最初打的比方是多边形越来越接近圆。可把一条直边分成四段，四段还在同一条直线上。要让脸颊转起来，新切面得有各自的倾斜。仓库里的[器形试验](README.md#同一块坯料三轮实测)也留了一个对照，把刀程设成零，面数照样增加，原来的硬棱却还在。

三轮细切把颧区转角超过 15° 的棱线总长从 **290.39 mm 缩到 36.14 mm**。眼下原来一整条宽折面，变成了许多更窄的转折。可对着侧面原画量了 27 个位置，最大的轮廓偏差反而从 **3.14 px 增到了 3.81 px**。

19 个标志点都还在原位。两点之间的线，仍然可以变。棱线短了，只能说明这批硬折少了。再多切一轮值不值，得同时看侧脸。[查看测量范围和局限](METHOD.md#早期肖像试验的边界)

## 把灯固定，再谈柔化

第一组试片只切换普通平滑着色。两张图的相机、灯光、材质和采样相同。看鼻翼和下眼睑，在这个尺寸上，差别很小。

| 平面着色 · 480 × 596 | 普通平滑着色 · 480 × 596 |
| :---: | :---: |
| [<img src="jiyue-L09-flat.png" width="370" alt="L08 几何的平面着色试片">](jiyue-L09-flat.png) | [<img src="jiyue-L09-smooth.png" width="370" alt="同一模型只打开普通平滑着色的试片">](jiyue-L09-smooth.png) |

接下来我们调了窗光，也调了皮肤。直接拿新图和旧图比较，会把灯光的贡献一起算进去。于是又做了一次回退，**在 L09 的灯下，把 L08 的头颈换回来。**

[![左为原画，中为 L09 场景中换回 L08 头颈着色与材质，右为 L09 成片同机位试样。](jiyue-L09-control.png)](jiyue-L09-control.png)

只比较中、右两张。两边的眼球、耳朵、毛发、灯光、相机和降噪设置相同。沿着鼻梁往下看，中图鼻翼外侧有两道突然折亮的边，右图的亮部逐渐退进脸颊。再看嘴角，唇面有了细纹，唇缝依旧清楚。这里能看出**头颈着色和材质合起来的效果**，单凭这两张图还分不出各自贡献了多少。

我们调整了渲染器计算受光时用的方向，也就是着色法线。在脸颊上，让这个方向从一个小面逐渐过渡到下一个。靠近眼睑、鼻孔和唇缝，就缩小相邻面的影响。皮肤再分开处理底色、反光的粗糙程度和微小凹凸。整个过程保留了 L08 的顶点位置。

## 第二次看到横纹，这次没有动网格

斜侧试片里，眼尾下方靠近耳朵的地方多了几条细横纹。上一次横沟来自网格，这一次我们先查了贴图。正面铺上去的小点，绕到脸侧时被横向拉长了。

| [修正前 · 看鬓角前方](jiyue-L09-turn-before.png) | [修正后 · 同一机位和光线](jiyue-L09-turn.png) |
| :---: | :---: |
| [<img src="jiyue-L09-turn-before.png" width="370" alt="斜侧试片，耳前的纹理沿横向拉伸">](jiyue-L09-turn-before.png) | [<img src="jiyue-L09-turn.png" width="370" alt="耳前逐渐改用物体空间细纹后的斜侧成片">](jiyue-L09-turn.png) |

在纹理图上，横向和纵向各走一格，量一下在脸上分别走了多远。两段距离的比值，在面颊内侧约为 **1.03**，在外侧约为 **4.56**。这是同一张脸上两个区域的读数。我们保留原来的贴图坐标，让正面投影在耳前逐渐淡出，改用按三维空间距离生成的细纹来接。放大两张原图，能看到变化集中在靠近鬓角的位置。

<details>
<summary>怎样用上面两张 PNG 复查改动范围？</summary>

两张图均为 740 × 925。用左上角作原点，取下表中的矩形，包含左、上边界，排除右、下边界。对每一对相同坐标的像素，取 8 位绿色通道的差值绝对值，再求平均。

| 位置 | 左，上，右，下 | 平均绝对变化，0–255 |
| --- | --- | ---: |
| 额头 | 205，274，312，320 | 0.0002 |
| 面颊内侧 | 337，468，388，520 | 0.0452 |
| 面颊外侧 | 431，478，478，538 | 2.2961 |
| 耳前 | 468，475，503，529 | 2.8243 |

上面的 1.03 和 4.56 来自原模型上两个面颊区域，按朝向相机的三角面投影面积取加权中位数，未计头发遮挡。仅凭 PNG 能复核表内的图像变化，无法重算三维贴图伸展率。采样和降噪也会影响像素，变化量不能代表相似度。

</details>

## 毛孔留下了，眉毛却脏了

第一次降噪把一些皮纹和发丝一起抹掉了。关掉引导图的预滤，皮纹回来了，发际和眉边又出现颗粒。最后我们让同一帧的采样走两遍降噪，按材质混合结果。脸上多留一点细纹，头发边缘多用预滤后的结果。

[![L09 独立渲染的微距。上睑、下睫毛、鼻孔边缘与唇纹。](jiyue-L09-macro.png)](jiyue-L09-macro.png)

*微距 · 672 × 924。这里缩小了相机的取景范围，单独渲染。看得见唇纹，也看得见下睑偏锐、下睫毛间距过于整齐。*

## 下一刀怎么判断

| 看到的现象 | 先做哪项检查 | 这次的判断 |
| --- | --- | --- |
| 正侧轮廓或遮挡有问题 | 把材质拿掉，转到侧面看剪影 | 下颌接颈处仍有硬折，留给下一轮局部修形评估 |
| 剪影没变，亮部突然断开 | 固定灯光，只换着色和材质 | 鼻翼旁先试局部法线，保留鼻孔边界 |
| 正面正常，斜侧出现细横纹 | 比较同一格贴图在不同位置的实际长度 | 耳前逐步换用三维空间细纹 |

**如果下一刀的理由只是“这里看起来有一条线”，就先转动模型。** 这次，两条看起来相似的横线，一条要回去看面怎么转，另一条要看纹理怎么铺。

<details>
<summary>制作参数、核验范围和公开资料</summary>

- 用 Blender 4.5.17 LTS 和 Cycles 制作静帧。五个主体网格共 379,784 个三角面。对比 L08，顶点位置、拓扑、UV、顶点色、19 个标志点以及 94,308 根头发和眉睫的路径与半径保持一致。未新增动画绑定。
- 沿网格边传播法线 30 步，按边长和方向加权，单点最大方向变化约 15.96°。可对照 [Blender 自定义法线接口](https://github.com/blender/blender/blob/blender-v4.5-release/source/blender/makesrna/intern/rna_mesh_api.cc)。
- 三张 2048 × 2048 纹理分别控制肤色、粗糙度和微凹凸。脸部次表面散射使用 Random Walk，权重 0.32。凹凸节点的距离设为 0.06 mm，这是着色参数，不能用来推断真实毛孔深度。见 [Blender 凹凸节点](https://github.com/blender/blender/blob/blender-v4.5-release/source/blender/nodes/shader/nodes/node_shader_bump.cc)。
- 两路降噪分别用原始和准确预滤后的法线与反照率作为引导。原始引导一路在皮肤、耳朵和眼睛占 87%，在其余材质占 23.5%。权重来自本次试片。[Open Image Denoise 引导图说明](https://github.com/RenderKit/oidn#rt)

</details>

## English

**Liang Jiyue L09 · When should we stop carving?** Three cutting passes shortened sharp cheek edges, yet the largest measured profile error grew from 3.14 to 3.81 pixels. We kept the L08 mesh fixed and tested how much of the remaining crease beside the nose came from shading and skin materials.

In the [matched-light comparison](jiyue-L09-control.png), compare the middle and right portraits. Only the head and neck shading and materials change. The [first three-quarter render](jiyue-L09-turn-before.png) also showed stretched texture near the ear. In the [final render](jiyue-L09-turn.png) object-space detail gradually takes over on the side of the cheek. The original UVs stay fixed.

---

**案例范围**　姜晋提出方法与造型方向，群星（OpenAI Codex）协作建模、渲染、核验与记录。L09 是独立肖像工程的静帧案例。以上为制作自检，未做独立相似度评测。[v0.1.0](https://github.com/yunlijiang345-wq/StarCarve/releases/tag/v0.1.0) 的 Python 示例演示几何切削，不能直接生成这组肖像。原始工程、贴图和毛发数据未公开。肖像原画和渲染图仅供案例展示，不在代码的 GPL 许可范围内。

*The portrait images are for case-study display only and are excluded from the code license. The public demo covers geometric carving. The portrait production files remain private.*
