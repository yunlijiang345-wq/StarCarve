# 器物实验 · 从一句话到能复查的 OBJ

[回到 Skill](SKILL.md)　·　[验收卡](STUDIO-REVIEW.md)

请先由用户本人下载并导入 Skill。以下命令都在解压后的 `starcarve-studio` 文件夹运行。也能在含相同源码的仓库根目录运行。命令行中的 `python` 可按本机替换为 `python3` 或 `py -3`，先用 `python --version` 核实版本至少为 3.10。全部依赖都在标准库。无写入权限时给 `--out` 一个可写的新路径。

## 听取要求

创作者说“肩部要柔和，口沿和底足要收得住”。先确定两个决定。把能改的部位标为瓶腹和肩部，把口沿、底足与内壁设为保护区。确认“柔和”是否指折线减少，还是瓶子本来就要更瘦。前者先看原坯与末刀，后者先改腹部比例。不要把一次“柔和”直接解释成加深每一刀。

## 先照做，再试自己的想法

```sh
python run_study.py --out study-a
python run_study.py --verify study-a
python guard_obj.py study-a/pass-00.obj study-a/pass-03.obj --mode carve --plan study-a/report.json
```

双击 `study-a/index.html`，或直接看 `preview.png`。前四幅依次是原坯、三轮切削，最右是等面数的零刀程对照。点表格中阶段名可取回 OBJ。Blender 导入时用同一轴向、同一比例和平面着色，避免额外平滑。默认末刀 21,504 个三角面，核对原始保护点 130 个，位移应为零。保护点数与细分后受保护采样数是两个统计口径。

```sh
python run_study.py --out study-b --belly 1.08 --neck 0.90 --sides 10 --passes 2 --strength 0.72
python run_study.py --verify study-b
```

上面演示几个开关。做正式对照请一次只改一项。例如“再稳一点，细脖子别变”可以只改 `--belly 1.08`，保留 A 的颈宽与刀数，看看轮廓重心是否下移。两次结果分开放。

| 开关 | 可用值 | 改变了什么 |
| --- | --- | --- |
| `--belly` | 0.8–1.2 | 腹部半径倍率 |
| `--neck` | 0.8–1.3 | 瓶颈和口沿一带的初始比例 |
| `--sides` | 8–16 整数 | 原坯每圈的边数 |
| `--passes` | 1–3 整数 | 切削轮数，末刀文件编号随之改变 |
| `--strength` | 0.25–1 | 试切强度，同时影响落刀范围和限深 |

### 一次有意制造的困难

```sh
python run_study.py --belly 0.8 --neck 0.8 --out thin
python run_study.py --verify thin
```

打开 `thin/report.json`。看 `declined`，再比 `requested_strength` 与 `parameters.strength`。本机试跑中，强度 1、0.8、0.64 都被拒绝，重新从原坯以 0.512 试切才通过。判据是可编辑外壁在原扇区方向上与同高度内壁的投影余量至少 0.012 个模型单位。每个三角形检查角点和边跨过的内壁环高度。只对本例的规则旋转器物有效，不代表最薄壁厚，未检查任意自交、强度或可打印性。

若出现 `warnings`，先把对应轮和前一轮并排看。陡棱总长是转角超过 15° 的内部棱长之和。`bend_energy` 是内部棱长乘转角度数平方的总和。它们都不衡量美感。保留功能性锐边时局部最大角可以不变。体积按封闭定向三角网格计算，留意削去的体积是否让器物过瘦。

## 换自己的三角面

`starcarve.py` 是通用有限切削器，`run_study.py` 是专门的器物实验。**不要用通用 OBJ 往返替换带 UV、骨骼或曲线的原工程。** OBJ 只处理几何，原生工程单独备份。含负索引、多边面、退化面、不一致绕序或非流形连接时先修正导出。保留点序与变换，在两个版本中使用同一坐标系。

1. 复制 `demo.json` 作结构样例，改成自己的 `my-plan.json`。`locks` 填从 1 开始的原始顶点号。点保护不会自动保护两点之间的所有轮廓。认为不能动的一片区域应覆盖它的全部必要点。
2. `budget` 为累计刀程，`reach` 为单刀影响距离，`depth` 为单刀限深，均按输入网格单位。`min_degrees` 为参与判定的角度下限，`shoulder` 为凹槽肩部的作用系数。先测局部尺寸与材料余量。不可照搬示例尺度。缺少尺度时先用 `budget` 为 0 的副本做对照。
3. 每轮把一个三角形分成四个。若原有 F 面、试 n 轮，先验算 F × 4ⁿ 不超过公开引擎上限 250,000。先试一轮。超限就减少轮数或另做小型测试片，保留母版。
4. 运行下面两步。把 `01` 换成实际轮次。`--mode carve` 需要至少一个要保护的点，按已知的分裂顺序核对连接和原点号。切削前后的顶点顺序如果被软件重排，先直接对比未重新导出的 OBJ。

```sh
python starcarve.py --input sample.obj --plan my-plan.json --out trial
python guard_obj.py sample.obj trial/pass-01.obj --mode carve --plan my-plan.json
```

只换材质时用 `python guard_obj.py old.obj new.obj`。默认要求全部坐标和三角连接相同。允许局部变形时用 `--mode deform --plan my-plan.json`，只量锁点且要求连接相同。默认容差 0，可显式加 `--tolerance` 并记录单位。退出码 0 为通过、1 为数据不符、2 为输入或运行错误。它不验证 UV、法线、曲线、骨架和形态键，也不能自动判断相似度。

`python -m unittest -v` 运行本包自测。`--verify` 在同一 Python 环境按记录重建并核对输出。不同数学库或 Python 版本可能造成浮点末位差异。摘要用于发现文件变化，不能单独证明作者身份。
