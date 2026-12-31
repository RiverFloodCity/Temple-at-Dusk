# 塔影将暮 · 人物、道具与飞船模型来源

[项目主页](https://github.com/RiverFloodCity/Temple-at-Dusk) · [自产包及基础素材](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/main/docs/ASSETS.md) · [制作署名与改动](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/main/CREDITS.md) · [核对版本 `3d3c6fd`](https://github.com/RiverFloodCity/Temple-at-Dusk/commit/3d3c6fd5f6839d9d80cd63d8d209a47250983c75) · 2027-01-01

**按用途选模型。** 只看五塔可直接运行 [demo.py](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/demo.py)。查正片用过的素材，从下方 4 套头部、7 组人物与道具、6 款飞船中挑选即可。其余 37 个来源供比对或替换。

**读表方法。** 点模型名看作者原页，点「下载」取文件。数字为 MiB。GLB 来自 AllenAI Objaverse 归档，ZIP 来自 Internet Archive 的 Thingiverse 归档。「原包」和「原始 FBX」需到作者页选择 Download → Original format，可能需要登录。归档是当时取得的版本，和作者当前提供的格式或内容可能不同。

> 这个索引提供制作时用过的原作入口。下载后通常还要适配网格、材质和绑定。当前公开的 [assets-v1](https://github.com/RiverFloodCity/Temple-at-Dusk/releases/tag/assets-v1) 包含 20 个自产文件，[基础素材表](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/docs/downloads.csv) 列出 318 个 Poly Haven 与 MakeHuman 文件。两处都不含完整的角色库、舰船库或分镜工程。

## 正片采用的 17 个来源

### 头部 · 4

| 编号 | 模型与原作页 | 作者 | 来件许可 | 下载 | 采用范围 |
| --- | --- | --- | --- | --- | --- |
| F01 | [阿索卡 · Ahsoka](https://sketchfab.com/3d-models/ahsoka-3d0c82c954b949189a8c6492828f680b) | inkrose | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 2.9](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-118/3d0c82c954b949189a8c6492828f680b.glb) | 头、眼、面纹、头饰和头尾 |
| F02 | [安纳金 · TCW S7](https://sketchfab.com/3d-models/anakin-skywalker-the-clone-wars-season-7-e13fc6ca3df14bb986a224afdd0ef8af) | BenJ12 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [全身 GLB · 12.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-044/e13fc6ca3df14bb986a224afdd0ef8af.glb) | 提取头部，修复 22 组表情键 |
| F03 | [欧比旺 · TCW 绑定版](https://sketchfab.com/3d-models/obi-wan-kenobi-clone-wars-version-rigged-290e6f6bf0874bf5b565be050dbe7766) | Raxy3D / ezranbridger | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [原包](https://sketchfab.com/3d-models/obi-wan-kenobi-clone-wars-version-rigged-290e6f6bf0874bf5b565be050dbe7766) | 眼、须、发、头和眉 |
| F04 / 098 | [帕德梅 · Padme Head 2](https://sketchfab.com/3d-models/padme-head-2-de9866aa9f7f4468b915d526cef455b6) | skullvez | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [原始 FBX](https://sketchfab.com/3d-models/padme-head-2-de9866aa9f7f4468b915d526cef455b6) · [对照 GLB · 1.3](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-055/de9866aa9f7f4468b915d526cef455b6.glb) | F04 用原始 FBX、贴图和表情键 |

- **F02 安纳金** 请认准 BenJ12 的作品 ID 尾号 `ef8af`。制作时从全身 GLB 拆出 `Anakin_Head.blend` 和 `Anakin_Head.glb`，重建眉和脸的同序形态键。下方 004 是另一份同作者模型。
- **F03 欧比旺** 原包记录名为 `obi-wan-kenobi-clone-wars-version-rigged.zip`。Raxy3D 制作模型，ezranbridger 添加绑定。
- **F04 帕德梅** 原包记录名为 `padme-head-2.zip`。098 与 F04 是同一作品的不同文件，归档 GLB 不含原有的表情键。F03 和 F04 的原始 ZIP 已与制作记录核对，摘要见 [来源表](model_sources.csv) 的 `manual_zip_sha256` 列。

### 人物、战甲与道具 · 7

| 编号 | 模型与原作页 | 作者 | 来件许可 | 下载 | 采用范围 |
| --- | --- | --- | --- | --- | --- |
| 001 | [尤达 · 骨骼版](https://sketchfab.com/3d-models/yoda-rig-161ecf7f6a6647ae88a8a9dbba6f0cc5) | TheWorm | [BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | [GLB · 3.6](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-041/161ecf7f6a6647ae88a8a9dbba6f0cc5.glb) | 改制头、耳、手和足 |
| 014 | [艾拉·塞库拉](https://sketchfab.com/3d-models/aayla-secura-ed82abd0d70e407188f2753b3728ddf1) | Nyxxakai | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 13.0](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-132/ed82abd0d70e407188f2753b3728ddf1.glb) | 剑柄与头尾控制线 |
| 016–034 | [欧比旺战甲 · 19 件](https://www.thingiverse.com/thing:3025612) | Aaron Hughes (JustTheBigBaby) | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 17.0](https://archive.org/download/thingiverse-3025612/General_Kenobi_Armor_3025612.zip) | 采用 017–034 |
| 035–047 | [天行者战甲 · 13 件](https://www.thingiverse.com/thing:3025979) | Aaron Hughes (JustTheBigBaby) | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 6.2](https://archive.org/download/thingiverse-3025979/General_Skywalker_Armor_3025979.zip) | 采用 035–045、047 |
| 049–057 | [圣殿守卫 · 双刃光剑剑柄](https://www.thingiverse.com/thing:1757286) | Brad Harris (CaseStudyno8) | [BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | [ZIP · 3.3](https://archive.org/download/thingiverse-1757286/Temple_Guard_Lightsaber_1757286.zip) | 采用 053–057 |
| 067 | [格罗古](https://sketchfab.com/3d-models/baby-yoda-grogu-485192995fea4845a92b3fd92b8b188e) | mister dude | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 4.6](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-135/485192995fea4845a92b3fd92b8b188e.glb) | 改制头部与表情 |
| 097 | [Marksman-H 训练遥控球](https://sketchfab.com/3d-models/star-wars-training-marksman-h-combat-remote-1390b89f3d2e47a6843c1bc6f24d7e1d) | alexeyshadrin80 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 5.9](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-094/1390b89f3d2e47a6843c1bc6f24d7e1d.glb) | 重排网格，恢复感应器等结构 |

三位数沿用 [导入脚本](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/studio/atelier/inventory.py) 的文件序号。表中两套战甲各含一个 `Collar.stl`，其编号为 016 和 046。正片署名将这两件排除在采用范围外，但[战甲预处理脚本](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/prep/armour.py) 会读取 016–047 全部 32 件。若要运行该步骤，请保留两套完整文件及各自目录。

### 飞船 · 6

| 编号 | 模型与原作页 | 作者 | 来件许可 | 下载 | 采用范围 |
| --- | --- | --- | --- | --- | --- |
| V01 | [LAAT/i · 克隆人炮艇](https://sketchfab.com/3d-models/laat-low-altitude-assault-transport-cf7f6043210a418abdd818d5e8dd0fd8) | Mind Mulch for The Masses | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 2.2](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-022/cf7f6043210a418abdd818d5e8dd0fd8.glb) | 停机坪运兵位 |
| V02 | [Delta-7B · 绝地战机](https://sketchfab.com/3d-models/delta-7b-aethersprite-class-light-interceptor-5533beb5c09c41438b2c8f54ea670a8e) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 2.1](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-152/5533beb5c09c41438b2c8f54ea670a8e.glb) | 单座停机位，导航机器人居中 |
| V03 | [Delta-7 · 绝地战机与超空间环](https://sketchfab.com/3d-models/delta-7-aethersprite-class-light-interceptor-16d9c29231b24df0ab92376eb39930d8) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.3](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-074/16d9c29231b24df0ab92376eb39930d8.glb) | 离场战机，只取机体集合 |
| V05 | [Nu 级 · 共和国攻击穿梭机](https://sketchfab.com/3d-models/nu-class-shuttle-d018191fddfe480daa1a95160cbe4763) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.8](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-056/d018191fddfe480daa1a95160cbe4763.glb) | 停机坪折翼接驳 |
| V06 | [T-6 · 绝地穿梭机](https://sketchfab.com/3d-models/t-6-shuttle-f3a1d27293e14616b22e9c55a365bc80) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.4](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-080/f3a1d27293e14616b22e9c55a365bc80.glb) | 同一 GLB 分出水平翼和垂直翼 |
| V07 | [Eta 级 · 绝地外交穿梭机](https://sketchfab.com/3d-models/eta-class-shuttle-6679f1be4bce4e8e9c8aadf7ba5e7fca) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.5](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-060/6679f1be4bce4e8e9c8aadf7ba5e7fca.glb) | 收翼与放翼共用船体 |

Johnny.D 当前显示名为 Teck S.，账号为 [joaocarlos98](https://sketchfab.com/joaocarlos98)。T-6 的水平翼与垂直翼共用一个原始 GLB。六款飞船对应 [flightlibrary.py](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/studio/atelier/flightlibrary.py) 读取的七个集合，Delta-7 的超空间环未单独入选。

## 研究和备选 · 37 个来源

### 人物、服饰、机器人与道具 · 30

| 编号 | 模型与原作页 | 作者 | 来件许可 | 下载 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 002 | [尤达 · 静态版](https://sketchfab.com/3d-models/yoda-1b82ccf44f0b4ce788c4077bda0fb157) | Stym | [BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | [GLB · 7.5](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-142/1b82ccf44f0b4ce788c4077bda0fb157.glb) | 候选 |
| 003 | [欧比旺 · 低模](https://sketchfab.com/3d-models/obi-wan-kenobi-644b3124acc04e5eb821efc77c298854) | Gorillapoo965（现 Jrayman） | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.2](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-148/644b3124acc04e5eb821efc77c298854.glb) | 早期候选，绑定版见 F03 |
| 004 | [安纳金 · 第七季](https://sketchfab.com/3d-models/anakin-skywalker-clone-wars-season-7-2e697f3b1f47470d8a21483bc8d6b71e) | BenJ12 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 11.2](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-147/2e697f3b1f47470d8a21483bc8d6b71e.glb) | 早期全身版，正片头部见 F02 |
| 005 | [安纳金 · 绝地服装](https://sketchfab.com/3d-models/anakin-skywalker-jedi-robes-4dd6d2a49310481ba0717a71ef76f100) | Jordan Ashton Talley | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 6.4](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-140/4dd6d2a49310481ba0717a71ef76f100.glb) | 候选 |
| 006 | [阿索卡 · T 姿](https://sketchfab.com/3d-models/ahsoka-tano-1bae2a15b8ad409794acb20710ccd76d) | KevBot | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.1](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-124/1bae2a15b8ad409794acb20710ccd76d.glb) | 早期候选，正片头部见 F01 |
| 007 | [阿索卡 · A 姿](https://sketchfab.com/3d-models/ahsoka-tano-473e83d6f5764fa69d6e6cd7f607a629) | subirats2000 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.9](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-148/473e83d6f5764fa69d6e6cd7f607a629.glb) | 早期候选，正片头部见 F01 |
| 008 | [基-阿迪-芒迪](https://sketchfab.com/3d-models/star-wars-low-poly-3d-characters-79e1578a33e44955ab3aaebb874994d0) | aitordsgn | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 6.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-048/79e1578a33e44955ab3aaebb874994d0.glb) | 从多人合集提取，居中并去掉动画 |
| 009–011 | [普洛·孔 · 3 件](https://www.thingiverse.com/thing:4196119) | Tyler Larsen (assaultsloth) | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 98.9](https://archive.org/download/thingiverse-4196119/Plo_Koon_for_Legion_4196119.zip) | 候选 |
| 012 | [费斯托 · 重制版](https://www.thingiverse.com/thing:4858599) | Tse Tso (Tse_Tso) | [BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | [ZIP · 2.5](https://archive.org/download/thingiverse-4858599/Star_Wars_-_Jedi_Master_Kit_Fisto_-_Remix_4858599.zip) | 重制版，上游归属待核 |
| 013 | [莎克蒂](https://sketchfab.com/3d-models/shaak-ti-7af69133613e4035939b1bcc42a5d652) | Luan.Pezzatti | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 5.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-103/7af69133613e4035939b1bcc42a5d652.glb) | 头饰研究 |
| 015 | [欧比旺 · 战甲胸像](https://sketchfab.com/3d-models/obi-wan-kenobi-clone-wars-star-wars-4d31b8c322794666923aba082aeab382) | Christian Day | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 58.8](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-108/4d31b8c322794666923aba082aeab382.glb) | 早期候选，绑定版见 F03 |
| 048 | [圣殿守卫面具](https://sketchfab.com/3d-models/jedi-temple-guard-mask-aaa6436edb9144fda9d7d3f794a7f2d7) | Greggory_Fisher | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.1](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-125/aaa6436edb9144fda9d7d3f794a7f2d7.glb) | 候选 |
| 058 | [科幻服饰男性 · 骨骼版](https://sketchfab.com/3d-models/male-full-body-star-wars-themed-character-214c746048f643738977312d9f2d7016) | Ready Player Me | [BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | [GLB · 5.5](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-150/214c746048f643738977312d9f2d7016.glb) | 候选 |
| 059 | [绝地武士 · 设计稿模型](https://sketchfab.com/3d-models/character-design-jedi-knight-97433f9ae0bd429f9e4687cca6e589bf) | Jesús Lissen | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.6](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-021/97433f9ae0bd429f9e4687cca6e589bf.glb) | 候选 |
| 060 | [男性绝地 · 带底座](https://www.thingiverse.com/thing:4027369) | Scoots291 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 6.1](https://archive.org/download/thingiverse-4027369/Jedi_male_4027369.zip) | 候选 |
| 061 | [女性绝地 · Roth Valk](https://sketchfab.com/3d-models/roth-valk-cd3b8383ce90453991de4cd3086a6a22) | Chirioz | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 7.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-149/cd3b8383ce90453991de4cd3086a6a22.glb) | 候选 |
| 062 | [科幻服饰女性 · 骨骼版](https://sketchfab.com/3d-models/female-star-wars-themed-avatar-ce52805c04a646719bab53f92a3f35ac) | Ready Player Me | [BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | [GLB · 3.9](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-045/ce52805c04a646719bab53f92a3f35ac.glb) | 候选 |
| 063 | [蒙眼女性绝地 · 带底座](https://www.thingiverse.com/thing:4027372) | Scoots291 | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 3.2](https://archive.org/download/thingiverse-4027372/Blindfolded_female_jedi_4027372.zip) | 候选 |
| 064–066 | [兜帽绝地 · 双剑／抬手／提列克人](https://www.thingiverse.com/thing:4336190) | Michael Wood (MysticPigeon) | [BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | [ZIP · 15.1](https://archive.org/download/thingiverse-4336190/Jedi_Knight_4336190.zip) | 三种造型共用一个 ZIP |
| 068 | [女性维修工 · 骨骼版](https://sketchfab.com/3d-models/sci-fi-labor-worker-woman-25347fad949c425e8408c70d9fe90f3c) | Flavor | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 7.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-080/25347fad949c425e8408c70d9fe90f3c.glb) | 候选 |
| 069 | [独立工作服](https://sketchfab.com/3d-models/sci-fi-worker-outfit-41e2c7ca78f149ac891f83e2ba8618ec) | benjaminjfarley | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) ⚠ | [GLB · 2.0](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-121/41e2c7ca78f149ac891f83e2ba8618ec.glb) | 当前页标为 BY-NC，见下文 |
| 070 | [雷克斯](https://sketchfab.com/3d-models/clone-trooper-rex-ct-7567-cd3ce0a7b9ed4b36bbcf41b906a590bf) | Ayan | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 20.4](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-083/cd3ce0a7b9ed4b36bbcf41b906a590bf.glb) | 克隆人甲比例研究 |
| 071 | [科迪 · Phase I](https://www.thingiverse.com/thing:4262216) | josh Addante (Addantej) | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 31.2](https://archive.org/download/thingiverse-4262216/base_4262216.zip) | 候选 |
| 072–091 | [科迪 · Phase II 头盔](https://www.thingiverse.com/thing:5797467) | Tyler (FettJunkie) | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [ZIP · 27.6](https://archive.org/download/thingiverse-5797467/Revenge_of_the_Sith_Commander_Cody_Helmet_5797467_5797467.zip) | 20 个 OBJ，清理材质引用 |
| 092 | [501 · Phase II](https://sketchfab.com/3d-models/cl-tr-p2-501st-a851f3a2a37640c292f32b12518e03cb) | thomas_125（现 InterGalacticSupplyYard） | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 9.5](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-131/a851f3a2a37640c292f32b12518e03cb.glb) | 装甲比例研究，修正根节点平移 |
| 093 | [白盔 · Phase II](https://sketchfab.com/3d-models/old-phase-ii-clone-trooper-dc-15s-rigged-7db6b438deba4cf3ac947e336cb88554) | Greg McKechnie | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 6.5](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-038/7db6b438deba4cf3ac947e336cb88554.glb) | 装甲研究，移除枪械和错位骨骼 |
| 094 | [R2-D2](https://sketchfab.com/3d-models/r2-d2-low-poly-a5b37a5bcd314c5a82dd037555419c4c) | IgorLethe | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 3.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-029/a5b37a5bcd314c5a82dd037555419c4c.glb) | 机务机器人尺度研究 |
| 095 | [R4-A22](https://www.thingiverse.com/thing:812405) | Merrick Schoellig (Avioza) | [BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [ZIP · 0.2](https://archive.org/download/thingiverse-812405/R4_Astromech_Droid_812405.zip) | 候选 |
| 096 | [C-3PO](https://sketchfab.com/3d-models/star-wars-c3po-6bb0be59be404ab0b880a46783f69ade) | albertomarun | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.4](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-019/6bb0be59be404ab0b880a46783f69ade.glb) | 礼仪机器人尺度研究 |
| REF-A | [阿索卡 · TCW 胸像](https://sketchfab.com/3d-models/ahsoka-bust-ecbee346757049bea91d4f410185bb62) | thegraphicsgeek | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 10.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-069/ecbee346757049bea91d4f410185bb62.glb) | 结构对照，固定为生气表情 |

初始包中还有 9 个角色未附独立模型。下列两位数是角色编号，与上表的三位文件编号分开计数。

08 卢米娜拉、10 乔卡丝塔·纽、11 梅斯·温杜、13 少年卡尔·凯斯提斯、17 普通绝地学徒、20 普通绝地幼徒、22 学徒巴丽丝·奥菲、24 辛·德拉利格、26 共和国军官。

### 飞船 · 7

| 编号 | 模型与原作页 | 作者 | 来件许可 | 下载 | 备注 |
| --- | --- | --- | --- | --- | --- |
| V04 | [Eta-2 Actis · 绝地截击机](https://sketchfab.com/3d-models/eta-2-actis-starfighter-005a305e4a29404097f2900d9f61ae86) | Michell Yáñez Caballero | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 17.8](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-084/005a305e4a29404097f2900d9f61ae86.glb) | 双翼截击机，与 V07 穿梭机不同 |
| V04B | [Eta-2 Actis · 轻量备选](https://sketchfab.com/3d-models/star-wars-jedi-interceptor-b0b53a3a5ead46d580b8d4e0ce7f654b) | MrJamieMcC | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 2.0](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-095/b0b53a3a5ead46d580b8d4e0ce7f654b.glb) | 另一作者的轻量版 |
| V08 | [LAAT/le · 科洛桑巡逻艇](https://sketchfab.com/3d-models/laatle-e5cd402389f2449e90124e389db8cd78) | Johnny.D | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 0.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-003/e5cd402389f2449e90124e389db8cd78.glb) | 备选 |
| V09 | [ARC-170 · 共和国战斗机](https://sketchfab.com/3d-models/arc-170-fighter-d2b9834148e84c86a2423148db1f6705) | StarWars-Universe | [BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | [GLB · 5.1](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-146/d2b9834148e84c86a2423148db1f6705.glb) | 备选 |
| V10 | [LAAT/c · 重装载运艇](https://sketchfab.com/3d-models/low-altitude-assault-transport-carrier-c8414c065f8542aebaced6302f3e0347) | CodesterCody | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.2](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-111/c8414c065f8542aebaced6302f3e0347.glb) | 备选 |
| V11 | [Charger c70 · 共和国护卫舰](https://sketchfab.com/3d-models/star-wars-republic-frigate-b53f3436fa114d7b939789c24c92b9de) | iedalton | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 1.0](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-115/b53f3436fa114d7b939789c24c92b9de.glb) | 备选 |
| V12 | [Venator · 猎兵级歼星舰](https://sketchfab.com/3d-models/3dmodeling-texturing-practice-republic-venator-9d39819e733d48108537f00bef771957) | MarcRuiz | [BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [GLB · 6.7](https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/000-093/9d39819e733d48108537f00bef771957.glb) | 备选 |

## 文件核验与工程路径

根据来件索引，5 个制作资料包和仓库署名表去重后得到 **54 个模型来源**。43 个 Sketchfab 条目的公开元数据显示可下载。另 11 个 Thingiverse 原页在编制索引时访问受限，其归档 ZIP 均可读取。原索引记录了 53 个归档文件的下载结果与 SHA-256，共 42 个 GLB 和 11 个 ZIP，约 476.38 MiB。此数包括对照版 098，不含另取的两个原始 ZIP。

| 文件表 | 用来查什么 |
| --- | --- |
| [model_sources.csv](model_sources.csv) | 54 个来源。按 `credited_as_used=yes` 筛选 17 个正片来源。`archive_sha256` 校验完整下载文件，手动原包请看 `manual_original_zip` 和 `manual_zip_sha256`。 |
| [model_files.csv](model_files.csv) | 116 件包内文件。按 `source_key` 关联来源表的 `id`。其中 `FLEET` 为合并库，具体来源见飞船集合表。下载 ZIP 后按 `zip_member` 提取，`source_file_sha256` 校验提取文件，`package_file_sha256` 校验制作资料包内文件。 |
| [ship_collections.csv](ship_collections.csv) | 13 个 GLB 整理成 15 个集合时记录的朝向、缩放、尺寸等参数。`north_order` 1–7 为工程取用的顺序。 |

已逐一核对本地工程中 116 个文件的路径和 SHA-256，均与来件清单一致。按来件索引对原作归档与制作资料包的比对结果，**90 件一致**（`identical`），**25 件经过处理**（`processed`），**1 件为合并库**（`assembled`）。比对范围止于当时的输入包，未覆盖后续场景中的改动。25 件包括 008、072–091、092、093 和 F02 的两种输出格式。手动另取的 F03、F04 原始 ZIP 未计入 116 件。

| 工程位置 | 需要注意的内容 |
| --- | --- |
| `source/Cast/Assets/`、`source/Cast/Senator/35_Padme_Amidala/` | 初批 001–097 和帕德梅 098 的位置。导入脚本依赖清单顺序、路径和内容校验值。 |
| `assets/cast/study/` | [头部装配脚本](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/studio/cast/study/library.py) 读取 `Soft`、`Sky`、`General`、`Senator` 各自配套的 `.blend` 和 `.json`，并核对摘要。单独改名无法替代装配过程。 |
| `source/Temple_Ships/Temple_Fleet.blend` | 原包整理库，单位为米、−Y 朝前、+Z 向上。保留集合名、原点和材质后才能按脚本导出 `assets/ships/North.blend`。 |
| `delivery/Cast/Players/` | [角色调用脚本](https://github.com/RiverFloodCity/Temple-at-Dusk/blob/3d3c6fd5f6839d9d80cd63d8d209a47250983c75/studio/atelier/borrow.py) 在此查找已制成的角色库。原作下载链接仅提供制作输入。 |

## 许可与署名

许可列沿用制作资料包的记录。下载、改制和分发前请查看作者页、对应许可和上游权利。项目代码许可不覆盖第三方模型或影视设定。按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 分享时需保留适当署名、许可链接并说明改动。[NC](https://creativecommons.org/licenses/by-nc/4.0/) 限制商业用途，[SA](https://creativecommons.org/licenses/by-sa/4.0/) 要求分享改编作品时遵循相同或兼容的许可条件。

- 17 个采用来源中，15 个标注 CC BY 4.0，尤达 001 和圣殿守卫剑柄 049–057 标注 CC BY-NC 4.0。
- 069 工作服原记录为 CC BY 4.0，同一作品 ID 的当前页面标注 CC BY-NC。两条记录均保留在来源表。012 费斯托为重制版，上游归属待核。
- 归档链接仅供定位和校验。作者对模型的许可不代表已授予所涉及角色、舰船设计或标识的全部权利。
