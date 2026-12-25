# 沈渊双角试雕 · 第九期资料说明

[中文手记](../CASE-IX.md)　·　[English article](../CASE-IX-EN.md)　·　[项目许可说明](../RIGHTS.md)

> 《渊裔》中角色“沈渊”的形象著作权归格林所有。本文及所附资料仅用于记录、复核与分析 StarCarve 的试用结果。

角色形象及相关图像、视频不在本项目开源许可范围内。本文的展示不构成对第三方提取、改编或再分发上述素材的授权。形象著作权人及试用反馈提供者为格林。案例素材来自未闻我名的《渊裔》宣传片工程，Codex 协助测试和整理报告。

## 从哪一页开始看

- [五页试用报告](report.pdf)　第二页看同面数对照，第三页看原机位，第四页看时间，第五页看浅痕。原报告的每一页下方增列了形象署名和研究用途说明。
- [同面数互动页](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/IX/compare.html)　下载后在浏览器打开。拖动分界线或按左右键。对照两边单角均为 133,376 面。页面补充了形象署名和研究用途说明。
- [六秒同步转台](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/IX/turntable.mp4)　无声。左列为原始单角 2,084 面，右列为细切三轮后 133,376 面。两列的面数不同。转台保留试用方原文件。
- 正文配图均取自本次试用报告。角色工程、网格、贴图源文件与私人通信均未收录。

## 九组试切

同一对角，九组参数。P01 与 P02 只更改每点累计刀程上限。其余方案同时改变了若干条件。P03 在侧光下留下浅痕。表中降幅按双角上相邻面法线夹角超过 15° 的共边总长计算，每条边只计一次。

| 方案 | 轮数 | 单角锁点 | 累计上限 (mm) | 末轮双角折棱总长 (mm) | 降幅 |
| --- | ---: | ---: | ---: | ---: | ---: |
| P01 | 3 | 174 | 0.000 | 3,720.32 | 0.00% |
| P02 | 3 | 174 | 0.278 | 734.31 | 80.26% |
| P03 | 2 | 203 | 0.492 | 1,122.74 | 69.82% |
| P04 | 2 | 203 | 0.290 | 943.48 | 74.64% |
| P05 | 2 | 203 | 0.210 | 892.60 | 76.01% |
| P06 | 2 | 232 | 0.430 | 1,038.28 | 72.09% |
| P07 | 2 | 232 | 0.790 | 1,245.75 | 66.51% |
| P08 | 3 | 203 | 0.339 | 784.67 | 78.91% |
| P09 | 3 | 174 | 0.234 | 933.75 | 74.90% |

对照 P01 的刀程上限为零。P01 与 P02 均用 StarCarve。这里未比较其他建模算法。

## 哪些数字可以复算

在项目根目录运行 `python IX/check.py`。Python 3.10 及以上版本即可，无需安装第三方库。程序只读下列五张表，不联网，不写出模型。也可以把本目录单独下载，保留 data 文件夹，在此目录运行 `python check.py`。

| 资料 | 表中数据和检查范围 |
| --- | --- |
| [逐轮记录](data/rounds.csv) | 原模、三轮对照和三轮细切的面数、左右角长度、合计与降幅 |
| [按角复测](data/horns.csv) | 测试方使用另一套测量程序所得的长度、工具读数、体积和锁点最大位移。按记录核对两套长度及锁点读数 |
| [试切参数](data/trials.csv) | 九组逐轮记录。核对面数、降幅、刀程上限及 P01 与 P02 的对照条件 |
| [计时](data/times.csv) | 每种方案七组，分别核对左右角用时之和，取两轮、三轮的中位数。含写盘，不含调参、回绑、渲染 |
| [投影抽检](data/projection.csv) | 20 帧。每 0.5° 采样一个方向，表中保留每帧外凸轮廓偏差最大值。复算两列最大值。未测凹陷、遮挡和全部像素 |

表格由试用方提供的附表选列整理，字段名已统一。长度单位为毫米，体积单位为立方毫米，百分数列中的 80.262122 表示 80.262122%。时间为秒，轮廓偏差为像素。单角面数和双角合计长度切勿混用。四舍五入在计算后进行。

[试用提交](https://github.com/yunlijiang345-wq/StarCarve/tree/362e5d62ca071301845aa221a4dcd006c3c67063)中的 [starcarve.py](https://github.com/yunlijiang345-wq/StarCarve/blob/362e5d62ca071301845aa221a4dcd006c3c67063/starcarve.py) 与 [v0.1.0](https://github.com/yunlijiang345-wq/StarCarve/blob/v0.1.0/starcarve.py) 的脚本内容一致。本期复核只覆盖版本与附表。未取得与试切相匹配的两份独立输入网格，无法重新测量原始几何、绑定或投影。请勿把不同模型的顶点编号直接套入本例。

## Notes for readers

格林 holds the copyright to the design of Shen Yuan in *Yuan Yi* (《渊裔》). This article and its accompanying materials are provided solely to document, verify and analyze the StarCarve trial results. The character design, images and video are outside the project’s open-source license. Material from 未闻我名. Trial by 格林 with assistance from Codex.

Run `python IX/check.py` from the project root with Python 3.10 or later. The script uses the standard library to check five tables transcribed from the supplied data. It verifies the reported arithmetic and consistency. It cannot reproduce the private meshes, rig or renders. All nine trials concern a single pair of horns. P01 and P02 differ only in the travel cap. The interactive comparison holds the triangle count constant. The silent turntable shows the original and the carved versions at different triangle counts.

[Check script](check.py) · [GNU GPL v3 or later for the project code](../LICENSE)
