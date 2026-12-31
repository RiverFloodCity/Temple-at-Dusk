# 塔影将暮 · Temple at Dusk

**[▶ 在 B 站观看《GPT-6.3 Astra搭建科洛桑绝地圣殿》](https://www.bilibili.com/video/BV1rb2xzGEm9/)**

[![科洛桑落日中的五塔，点击前往 B 站观看](docs/sunset.jpg)](https://www.bilibili.com/video/BV1rb2xzGEm9/)

**Blender / Cycles　·　1920 × 1080　·　24 fps　·　26 镜　·　2 分 30 秒 12 帧**

从克隆人战争时期的科洛桑天际线出发，穿过圣殿长桥，沿高厅进入档案馆，再从议事塔回望入夜的城市。片头与片尾看向同一组塔楼，夕阳照亮的石墙逐渐隐入夜色，灯光勾出了建筑的轮廓。

这里收录短片的制作源码、分镜数据和摄影机轨迹。下面的画面取自正式版。想先看看五塔是怎么搭出来的，可以直接运行[独立示例](demo.py)。

| C06 · 中央高厅 | C09 · 档案馆上层 |
| :--- | :--- |
| [![立柱之间的光带与尽头的绝地徽记](docs/atrium.jpg)](docs/atrium.jpg) | [![从回廊望向蓝色档案柜与星象仪](docs/archives.jpg)](docs/archives.jpg) |
| **C15 · 中央塔下树庭** | **C27 · 蓝调时刻的五塔** |
| [![古树的金色树冠与庭院步道](docs/courtyard.jpg)](docs/courtyard.jpg) | [![夜幕中的圣殿、塔灯与城市航线](docs/blue-hour.jpg)](docs/blue-hour.jpg) |

## 只用源码生成五塔

在仓库根目录运行以下命令。示例用 Blender 5.2.1 测试，使用 Blender 自带的 Python 环境，无需下载模型、贴图或安装额外的 Python 包。

```sh
blender --factory-startup --python demo.py
```

脚本在新场景中生成圣殿基座、斜墙、入口、屋顶和五座塔，载入片头 C01 的 192 帧摄影机动画。按空格播放，按 F12 渲染当前帧。示例使用程序纹理和简化灯光，只展示建筑外壳。城市、交通和人物等完整场景元素仅出现在正式版中。

在没有图形界面的机器上，也可以用 CPU 渲染一张第 96 帧的静帧。

```sh
blender -b --factory-startup --disable-autoexec -noaudio -t 4 --python-exit-code 1 -P demo.py -o //output/temple_#### -F PNG -f 96
```

## 从建筑到镜头

| 想看什么 | 从这里开始 |
| --- | --- |
| 五塔的尺度、斜墙和结构重复 | [建筑几何](studio/sets/temple.py) · [几何工具](studio/lib/craft.py) |
| 大厅、档案馆和树庭的空间组织 | [高厅](studio/sets/atrium.py) · [档案馆](studio/sets/archive.py) · [庭院](studio/sets/garden.py) |
| 材质随视距和光线的变化 | [表面着色](studio/lib/finish.py) · [空气透视](studio/lib/air.py) |
| 人物如何走过建筑 | [步态](studio/cast/locomotion.py) · [人物调度](studio/cast/motion.py) |
| 建筑漫游与终剪的镜头选择 | [漫游分镜](Journey/cut/slate.csv) · [终剪对照表](Final/cut/Shots.csv) |
| 摄影机为何能一直运动到切点 | [弧长与转角计算](Conform/bin/trajectory.py) · [摄影机关键帧](Conform/cut/) |
| 正片如何生成 | [双进程渲染](Final/bin/duet.py) · [调色与合片](Final/bin/master.py) · [环境声](Final/bin/mix.py) |

摄影机位置沿轨迹按弧长采样，朝向按四元数转角单独分配。靠近议事塔的 C18 会降低世界空间的推进速度，避免窗框在最后几帧突然放大。人物和飞船继续按各自的场景时钟运动。

分镜表中的 S 和 J 分别指最初的短片和建筑漫游，C 是整合版镜号。终剪在 01:02 从 C10 训练厅外景直接切入 C12 室内，删除的 C11 留空。出点不含在镜头内。用 Python 标准库即可列出最终 26 镜的来源与时长。

```sh
(cd Final && python3 -B bin/mapcut.py)
```

## 素材下载

[下载自产素材包（74.35 MiB）](https://github.com/RiverFloodCity/Temple-at-Dusk/releases/download/assets-v1/Temple-originals-v1.zip) · [安装与校验说明](docs/ASSETS.md) · [318 项外部素材下载清单](docs/downloads.csv)

[人物、道具与飞船模型来源](docs/MODEL_SOURCES.md)列出正片采用的 17 个来源及 37 个备选与研究来源，附原作者页面、下载入口、制作路径和校验值。第三方模型需另行获取。

自产包收录庭院古树主干、建筑表面细节和服饰纹样等 20 个文件。运行 `python3 prep/fetch_public.py` 可从 Poly Haven 和 MakeHuman 获取基础素材。上方五塔示例可独立运行。

## 制作环境与素材

完整生产脚本以 Blender 5.2.1、Cycles、OpenColorIO、OpenEXR 和 FFmpeg 为基础。[依赖记录](studio/requirements.txt) 来自制作工作站的外部 Python 环境。部分批处理脚本使用 Linux 和 NVIDIA OptiX，并依赖本地素材目录与前版场景。

公开内容未附带分场工程、角色与飞船模型、原始参考资料、声音分轨、渲染底片或影片。完整重渲还需补齐分场工程和相关模型等输入。分镜表中的 `.blend` 路径用于记录制作时的对应关系。

## 许可证

本仓库中 RiverFloodCity 有权授权的原创内容采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)。使用和再分发时请留意第 2 条的排除条款。

本片为非商业同人创作。星球大战相关设定和第三方素材的权利归各自权利人，第三方素材仍适用原许可。有关原作者、许可标注和改制范围，请参阅[素材与署名](CREDITS.md)。
