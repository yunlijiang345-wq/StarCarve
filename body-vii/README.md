# StarCarve Body · 群星琢石人体量尺 1.0

姜晋（姜允礼）发起并提出按头高定尺、身体与衣物分量的工作方法。群星（OpenAI Codex）协助实现与测试。此包代码、说明、示例和 Skill 按 [GPL-3.0-or-later](LICENSE) 提供。无角色资产。保留原 StarCarve 0.1.0 的切削器与测试。

## 只想试一试

解压后双击 [ruler.html](ruler.html)，选自己的正面图。依次点发顶、下巴、指尖，观察距顶点数。下载 JSON 可以保存标点。换图前先导出。图片始终在浏览器里。

再打开 [sample/index.html](sample/index.html)。拖动高度，看看练习人台的腰和肩。转动支承线，注意方向变化。随包附有这个人台的 [OBJ](sample/form.obj)。在支持 Skill 的工具中可导入解压出的 starcarve-body 目录，或直接读 [SKILL.md](SKILL.md)。

## 换成自己的模型

在此目录打开终端，使用 Python 3.10 以上标准库，输出目录须尚未存在。

```sh
python body.py --out my-form
python body.py --obj sample/form.obj --count 58 --out my-levels
python body.py --obj sample/form.obj --levels 120 275 482 --out three-cuts
python -m unittest -q
```

将 sample/form.obj 换成你自己的路径。只用已应用变换的三角面 OBJ，正数顶点编号，Z 向上，负 Y 向前，坐标与读数用同一单位。先排除衣物、眼球和头发。输出 index.html、sections.csv、curves.json。等分模式取每个区间中点，指定模式用原坐标绝对 Z。58 等分方便试用，人体部位要另行定层。可在 Python 中调用 body.track(old, new, z, index=0) 取得新高度和两侧高差，先用 sc.read_obj(Path(...)) 读取前后两个同点序网格（import starcarve as sc）。该方法追踪网格边上的位置，无法自动识别换了点序的新解剖部位。

宽和厚取 X、Y 极差。支承线从 +X 开始每 15° 一个方向，90° 朝前。每个闭环单列，环序从左到右。多环、内洞、肢体接触时需人工认领。程序会检查面索引、边方向和开放截线，未检查全部自交。切面恰好经过顶点或共面区域时可上下移动少量再比较。大网格逐层扫描较慢，先用三层试读。

## 用原切削器做一次几何练习

```sh
python starcarve.py --out vase
python guard_obj.py vase/pass-00.obj vase/pass-03.obj --mode carve --plan demo.json
```

这会生成一只练习瓶的分步 OBJ 和报告。换网格需要自己的 plan，切削限制见 [上游说明](https://github.com/yunlijiang345-wq/StarCarve/blob/main/METHOD.md)。OBJ 流程只保留几何，无法继承绑定。量尺不会从照片恢复被挡住的身体，也不会自动生成带骨骼的角色。