# 塔影将暮　·　美术、素材与署名

《塔影将暮》是一部为委托方制作的非商业同人短片。星球大战、相关人物、标志、船型与世界设定的权利归各自权利人。模型条目中的许可来自原作者标注和来件清单。片中包含注明非商业条件的资产。这里记录完整制作过程使用的素材，仓库不分发原始模型或贴图。

以下编号沿用制作期资产记录。素材清单涵盖早期版本，完整归档中的部分附表不随源码发布。

查找原作与下载入口，请参阅[人物、道具与飞船模型来源](docs/MODEL_SOURCES.md)。

## 创作分工

委托方提供主题、圣殿夕照参照、人物与舰船资料、表演反馈和模型库。空间设计、建筑建模、角色改制、调度、镜头运动、材质、灯光、剪辑、声音和离线图册由 Codex 在本地工作站制作。摄影使用 Blender 与 Cycles。调色使用 Blender 的 AgX 和 OpenColorIO，线性底片处理使用 OpenEXR、OpenCV 及本项目的 C++ 工具，封装与播放检查使用 FFmpeg、x265 和 x264。

片中没有挪用影视对白、原声、配乐或演员录像。机器、风、衣料、脚步、训练刃、遥控球及房间反射均由本项目合成。片中人物按动画风格造型，不以真人演员的面部为复刻目标。

## 委托方来件

- **Temple_Dusk_Codex.zip** 提供圣殿外景、空间与叙事目标。参照图用于比对五塔轮廓、光向和城市层次。镜头中的墙体、天际线、交通、窗景均在三维场景中布置。
- **Temple_References.zip、Temple_Assets.zip、Padme_35.zip** 提供 35 组角色资料。可查 133 条参考记录、98 件来模、导入数据和分场使用表。三位数字指来模编号，两位数字指人物版号。统计单位包括单件甲片，不能把采用的部件数当作演员人数。
- **Temple_Ships.zip** 含委托方整理的集合、原始 GLB、参考及模型视图。使用其中 6 型、7 个集合，T-6 有两种翼位。另有本项目在同一 Eta 船体上制作的放翼状态。舰船表记录 13 份 GLB 的作者、来件尺寸、状况、采用与否和原文件摘要。参考图片与未采用的原始模型留在工作区。

### 采用来模的部分

|来模|原作与作者|原作许可|本片处理|
|---|---|---|---|
|001|[Yoda Rig](https://sketchfab.com/3d-models/yoda-rig-161ecf7f6a6647ae88a8a9dbba6f0cc5) · TheWorm|[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)|头、耳、手与足的改制，重建表面、姿态控制及衣物|
|014|[Aayla Secura](https://sketchfab.com/3d-models/aayla-secura-ed82abd0d70e407188f2753b3728ddf1) · Nyxxakai|[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)|光剑握柄及头尾控制线，按本片体型另制角色|
|017–045、047|Aaron Hughes / JustTheBigBaby · [指挥官甲一](https://www.thingiverse.com/thing:3025612) 与 [指挥官甲二](https://www.thingiverse.com/thing:3025979)|[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)|打印甲片分离、贴合胸肩弧度，重做着色、固定件、分件运动|
|053–057|[Temple Guard](https://www.thingiverse.com/thing:1757286) · Brad Harris / CaseStudyno8|[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)|整合武器分件，调整握距、比例和材料，执勤时收刃|
|067|[Baby Yoda / Grogu](https://sketchfab.com/3d-models/baby-yoda-grogu-485192995fea4845a92b3fd92b8b188e) · mister dude|[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)|改制头部、表情、肤色，另制身体和衣袍|
|097|[Marksman-H Combat Remote](https://sketchfab.com/3d-models/star-wars-training-marksman-h-combat-remote-1390b89f3d2e47a6843c1bc6f24d7e1d) · alexeyshadrin80|[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)|取八组网格，焊接并重排，恢复感应器、视窗和转轴，重制表面|

首批来模有 39 条采用记录，含网格改制及从形体提取的控制线。头饰 013、克隆人甲 070／092／093、机务和礼仪机器人 094／096 等用于截面、尺度或比例研究。帕德梅 098 与下列 F04 是同一作者、同一作品的不同文件。首批 GLB 用于对照，后补的 FBX 和原贴图用于正片。详见导入清单。

### 后补的四套头部

素材来自委托方提供的 `Temple_Faces.zip`、`obi-wan-kenobi-clone-wars-version-rigged.zip` 和 `padme-head-2.zip`。来件标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。头部来源与改动列出文件、原作链接、网格数及两次归档的 SHA-256。底网保留作者的局部坐标和拓扑，装配时统一比例、位置、眼线和场景光下的反射。为适配原有服装和动作，在颈线、眼睑和甲领附近另设可调的变形与约束。

|编号|作者与作品|使用范围|
|---|---|---|
|F01|inkrose · [Ahsoka](https://sketchfab.com/3d-models/ahsoka-3d0c82c954b949189a8c6492828f680b)|04 的头、眼、面纹、头饰和头尾，增加眨眼，调整头身比，分别处理三条头尾和衣领、肩部的接触|
|F02|BenJ12 · [Anakin Skywalker, The Clone Wars Season 7](https://sketchfab.com/3d-models/anakin-skywalker-the-clone-wars-season-7-e13fc6ca3df14bb986a224afdd0ef8af)|03、15 的头部与眉眼、发型，调整头身比、发梢与颈口的接触和眼球反射|
|F03|ezranbridger · [Obi-Wan Kenobi Clone Wars version — Rigged](https://sketchfab.com/3d-models/obi-wan-kenobi-clone-wars-version-rigged-290e6f6bf0874bf5b565be050dbe7766)|02、14 取眼、须、发、头和眉五组网格，调整头身比与颈根，适配胡须与领甲。保留本片身体、衣装和步态|
|F04|skullvez · [Padme Head 2](https://sketchfab.com/3d-models/padme-head-2-de9866aa9f7f4468b915d526cef455b6)|35 的头部网格、贴图与原表情键，兜帽下方接合颈口|

### 北坪与航道

以下来件均标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。委托方已在 Blender 中整理机轴、原点、米制尺度与初步材质。原始模型发布于 Sketchfab，来件注明经 AllenAI Objaverse 归档。本片另外制作了停放和飞行状态、改色、旧漆、结构细部、灯光与运动。模型、参考图和星战设定各自保留原有的权利归属。

|原作|作者|本片中的改动与用途|
|---|---|---|
|[LAAT/i](https://sketchfab.com/3d-models/laat-low-altitude-assault-transport-cf7f6043210a418abdd818d5e8dd0fd8)|[Mind Mulch for The Masses](https://sketchfab.com/mindmulchforthemasses)|后排运兵位，双座弧面舱盖、侧球舱、收边和减振支脚|
|[Delta-7B](https://sketchfab.com/3d-models/delta-7b-aethersprite-class-light-interceptor-5533beb5c09c41438b2c8f54ea670a8e)|[Johnny.D](https://sketchfab.com/joaocarlos98)|单座停机位，中央导航机器人与机腹起落架|
|[Delta-7](https://sketchfab.com/3d-models/delta-7-aethersprite-class-light-interceptor-16d9c29231b24df0ab92376eb39930d8)|Johnny.D|离场战机，偏置导航机器人、翼面旧漆和飞行轴|
|[Nu-class](https://sketchfab.com/3d-models/nu-class-shuttle-d018191fddfe480daa1a95160cbe4763)|Johnny.D|折翼接驳，开凿机首，另建双层气闸、舱门、十一级舷梯、起落架和推进器细部|
|[T-6](https://sketchfab.com/3d-models/t-6-shuttle-f3a1d27293e14616b22e9c55a365bc80)|Johnny.D|停机位水平翼、航道垂直翼，统一前缘、转轴、翼肋与引擎|
|[Eta-class](https://sketchfab.com/3d-models/eta-class-shuttle-6679f1be4bce4e8e9c8aadf7ba5e7fca)|Johnny.D|窄泊位收翼与塔外放翼，设定铰链、支架、飞行轴和检修接缝|

### 共用基础素材

- 人体底网格、参数形体、部分皮肤和绑定数据来自 [MakeHuman Community](https://github.com/makehumancommunity/makehuman)。对应数据沿用 CC0 资产许可。[社区许可说明](https://static.makehumancommunity.org/about/license.html)与程序本身的许可分列。角色另做形体调整、表情、服装、头部物种特征和表演控制。
- 石材、皮革、织物、树皮与环境光用到 [Poly Haven](https://polyhaven.com/) 的 [CC0 材料](https://polyhaven.com/license)。逐文件的作品名、作者、源页面及校验值见[材料册](delivery/Documentation/Ledger/PolyHaven.csv)。其中同一材料可以包含多张贴图。底色、法线、粗糙度与置换按具体物体重新组合。
- 装饰文字为生成的几何纹样。原声、影片静帧、网上角色图片和游戏画面均未作为成片画面或纹理插入。

