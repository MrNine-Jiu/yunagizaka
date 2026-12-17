# 夕凪坂 · 17时26分

**Yūnagizaka · 17:26**　｜　Blender 5.3.1　·　Cycles　·　35 秒　·　4K　·　30 fps

列车开走了。沿着雨棚下的灯带往前，经过三花猫汽水机和橘色长椅，抬头时站钟刚好走到 17:26。再往右看一眼，风从唱片店那边吹来。

[![夕凪坂的傍晚，站台风铃、唱片店和远塔同框](成片/预览/07.jpg)](https://github.com/MrNine-Jiu/yunagizaka/releases/tag/v1.0.0)

[下载 4K 正片](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-4K.mp4)　·　[下载 1080p 正片](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-1080p.mp4)　·　[单独下载 Blender 工程](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka.blend)　·　[下载全部工程资料](https://github.com/MrNine-Jiu/yunagizaka/archive/refs/tags/v1.0.0.zip)

## 一镜到底的 19.62 米

全片用一台摄影机连续走过 19.62 米。脚步由实际行走距离决定，转身时列车、车流和鸟鸣也跟着改变方位。全程没有配乐。戴上耳机，在 20.6 秒和 30.3 秒两次转头时，听听街道的声音怎样走近。

| ![三花汽水机](成片/预览/03.jpg) | ![第一次望向街口](成片/预览/05.jpg) | ![夕凪坂的站钟](成片/预览/06.jpg) |
| --- | --- | --- |
| **12.73 秒** · 第 383 帧<br>看瓶盖、价签和灯箱反光 | **20.57 秒** · 第 618 帧<br>近处的屏蔽门掠过，远塔几乎不动 | **25.00 秒** · 第 751 帧<br>站钟走到 17:26 |

## 怎样打开

- **只想看短片**　优先选 H.264 编码的 1080p 版。想看招牌小字和树梢的风动，可以下载 HEVC 10 位的原生 4K 版。[发布页](https://github.com/MrNine-Jiu/yunagizaka/releases/tag/v1.0.0)还收录了[八张 4K 无损剧照](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-4K-stills.zip)和[720p 试映](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-720p-proof.mp4)。
- **想改模型或机位**　用 Blender 打开 [夕凪坂 · 17时26分.blend](夕凪坂%20·%2017时26分.blend)。工程内含 100 张图像和 35 秒混音。按小键盘 **0** 切换相机，按空格预览，按 **F12** 渲染当前帧。先另存一个副本，方便回到定稿。
- **想逐帧学习**　完整解压项目，在浏览器中打开 [镜头笔记.html](镜头笔记.html)。播放器支持半速、逐帧、五条机位曲线和三条声音分轨。保留同级的 `成片`、`试映`、`制作` 目录即可离线观看。
- **想从脚本重建**　先读[制作手记](制作/制作手记.md)。重建会写入同名工程，请在副本里运行。场景围绕这条镜头搭建，楼背、楼梯底部和车厢深处保留了简化结构。

## 制作资料

| 资料 | 可以看到什么 |
| --- | --- |
| [场景制作指南](夕凪坂%20·%20Blender%20电影级场景制作指南.md) | 从构图、色彩、运镜到渲染预算，第 09 节是完整项目提示词 |
| [逐帧机位表](制作/逐帧机位.csv) | 1,050 帧的机位、视线、焦距与对焦距离 |
| [榉树修改前后](试映/修改对照/榉树同机位前后对照.png) | 同一机位对照树冠的高低层次、侧枝和透光处 |
| [现场录音来源](制作/现场录音来源.md) | 九份现场录音的作者、出处、取样区间与分轨处理 |
| [放映与工程说明](放映与工程说明.md) | 文件夹用途、时间轴标记、播放与编辑入口 |

![八张剧照总览](成片/剧照总览.jpg)

> 你在站台吹了 35 秒的晚风，我的笔记本吹了 5 小时 45 分 54 秒的热风。

原生 4K 渲染使用 RTX 5060 Laptop，耗时仅计算 1,050 帧画面的渲染。仓库保留制作所需的脚本、图像、分轨和 1080p 影片，逐帧 EXR 可按[批量渲染步骤](制作/制作手记.md)重新输出。
