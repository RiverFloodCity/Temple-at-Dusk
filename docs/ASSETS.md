# 素材下载与校验

[下载项目自产包 · 74.35 MiB](https://github.com/RiverFloodCity/Temple-at-Dusk/releases/download/assets-v1/Temple-originals-v1.zip) · [外部文件清单](downloads.csv) · [素材署名](../CREDITS.md)

## 项目自产包

把 ZIP 解压到仓库根目录，保留相对路径。包内有 20 个文件。

- `assets/derived/` 包含外墙雨痕与石材接缝、城市窗格、手部表面纹理和庭院古树主干网格。树皮材质需另外下载。
- `assets/cast/` 包含 13 张由脚本绘制的织物、刺绣和人物纹样遮罩。部分图案依照来件参考绘制，相关角色及标识的权利仍归原权利人。

在仓库根目录运行以下命令核对压缩包、解压并逐个检查文件。已有同名文件时保留本地版本。

```sh
echo "2c61edd4b207e60505de77057f7f5ef48825bbfcd18710dd6f731a7d323c5c04  Temple-originals-v1.zip" | sha256sum -c -
unzip -n Temple-originals-v1.zip
sha256sum -c docs/originals.sha256
```

## 从原站获取基础素材

[逐文件下载表](downloads.csv)列出了 318 个文件的下载地址、来源页、字节数、SHA-256 和目标路径。手动下载时，若 `zip_member` 有值，只需下载一次对应的 ZIP，再按该列从包内取出文件。校验值对应解压后的单个文件。

| 来源 | 数量 | 内容与版本 |
| --- | ---: | --- |
| [Poly Haven](https://polyhaven.com/) | 46 | 2K 材质与 2K、8K 天空 HDRI。每项作品页见表中 source_page |
| [MakeHuman 固定版本](https://github.com/makehumancommunity/makehuman/tree/a8bc2d54ff0ac92e78ff71431b1023eda42bf482) | 103 | 人体底网、形体参数、表情、绑定和许可文件 |
| [MakeHuman 系统资产 ZIP](https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip) | 169 | 从约 268 MiB 的原包中取用头发、眉睫、牙齿和皮肤等文件 |

也可以用 Python 3.10 及以上版本的标准库下载。脚本会跳过已通过校验的文件，遇到已有但内容不同的文件会保留并报告。网络中断后可重新运行。

```sh
python3 prep/fetch_public.py             # 下载两类基础素材
python3 prep/fetch_public.py --check     # 仅离线检查
```

只需要环境材质时使用 `python3 prep/fetch_public.py --only haven`，只需要人体素材时使用 `--only human`。原站可能更新或移除文件，校验不通过时请先核对版本。

## 还原范围

人物、道具和飞船请查阅[模型来源索引](MODEL_SOURCES.md)。其中列出[文件路径与校验值](model_files.csv)和[飞船集合参数](ship_collections.csv)。

[独立示例](../demo.py)无需下载以上文件。自产包和清单不含星战人物、飞船、武器等第三方模型及其改制网格，也不含分镜工程和渲染输出。仅安装这些素材仍无法直接重渲完整影片。仓库代码许可不替代第三方素材许可。
