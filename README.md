<p align="center">
  <a href="https://github.com/MrNine-Jiu/yunagizaka/releases/tag/v1.0.0">
    <picture>
      <source media="(max-width: 600px)" srcset="docs/media/cover-mobile.jpg">
      <img src="docs/media/cover.jpg" width="100%" alt="夕凪坂，夏日站台。夕阳下列车停在 4 号站台，雨棚下有三花猫汽水机、站钟和橘色长椅。点击进入影片与工程下载页。">
    </picture>
  </a>
</p>
<h1 align="center">夕凪坂 · 17时26分</h1>
<p align="center"><strong>沿着站台走，听夏天的风吹过唱片店。</strong><br><em>Yūnagizaka · 17:26</em></p>
<p align="center">
  <strong><a href="https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-4K.mp4">下载 4K</a></strong> · <a href="https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-1080p.mp4">下载 1080p</a> · <a href="https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka.blend">下载工程</a><br>
  35 秒一镜到底 · 48 kHz 立体声 · 无配乐
</p>
<p align="center">
  <img src="docs/media/tools.svg" alt="Blender 5.3.1 · Cycles 与 OptiX · 后期脚本 Python 3.12">
  <img src="docs/media/formats.svg" alt="OpenEXR 半精度 · FFmpeg H.265 · 4K UHD 30 fps">
</p>
<p align="center"><a href="#film">短片</a> · <a href="#walk">运镜</a> · <a href="#project">工程</a> · <a href="#notes">制作资料</a> · <a href="#render">渲染</a></p>

---

<a id="film"></a>

## 站台上的 35 秒

东滨方向的列车从左边驶过。雨棚下的灯一盏盏退到身后，汽水机顶上的三花猫戴着耳机，前面空着的长椅上也有一副。抬头时，站钟的秒针刚好走到十二。

<p align="center">
  <a href="https://github.com/MrNine-Jiu/yunagizaka/releases/tag/v1.0.0">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="成片/预览/07.jpg">
      <img src="docs/media/evening.webp" width="100%" alt="片尾向右望去，风铃的纸签在晚霞前摆动，飞叶掠过潮音唱片店。点击下载有声正片。">
    </picture>
  </a>
</p>

<p align="center"><em>第 28.4 秒起的静音片段 · 潮音唱片店</em></p>

戴上耳机再走一次。列车声渐渐远去，鞋底擦过地砖的声音清楚起来。第二次向右转头，街上的车声和鸟鸣移到面前。最后两声风铃，一声在 30.9 秒，一声在 33.3 秒。

[原生 4K · HEVC 10 位 · 188.7 MB](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-4K.mp4)　／　[1080p · H.264 · 70.4 MB](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-1080p.mp4)

<a id="walk"></a>

## 沿站台走 19.62 米

<p align="center">
  <a href="成片/预览/03.jpg"><img src="成片/预览/03.jpg" width="32%" alt="第 383 帧，三花猫汽水机"></a>
  <a href="成片/预览/05.jpg"><img src="成片/预览/05.jpg" width="32%" alt="第 618 帧，第一次望向街口"></a>
  <a href="成片/预览/06.jpg"><img src="成片/预览/06.jpg" width="32%" alt="第 751 帧，站钟指向 17 时 26 分"></a>
</p>

**[12.73 秒 · 三花汽水](成片/预览/03.jpg)**　先看灯箱在瓶肩上的一道白光。再往前走半步，瓶盖、价签和发光按钮依次从眼前掠过。

**[20.57 秒 · 第一次望向街口](成片/预览/05.jpg)**　盯住远塔，再看屏蔽门。近处的门柱很快滑出画面，塔尖却几乎留在原地。

**[25.00 秒 · 抬头看站钟](成片/预览/06.jpg)**　脚步放慢，视线沿着雨棚抬高。站钟走到 17:26 时，镜头再次转向街对面的唱片店。

[看八张剧照总览](成片/剧照总览.jpg) · [下载 4K 无损剧照](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-4K-stills.zip) · [对比 720p 试映](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka-720p-proof.mp4)

<a id="project"></a>

## 打开工程

**只想改模型或机位**　[下载独立工程](https://github.com/MrNine-Jiu/yunagizaka/releases/download/v1.0.0/Yunagizaka.blend)，用 Blender 5.3.1 打开。100 张图像和 35 秒混音都已打包。按小键盘 <kbd>0</kbd> 切到相机视角，按 <kbd>空格</kbd> 预览，按 <kbd>F12</kbd> 渲染当前帧。

**想逐帧拆解镜头**　[下载项目压缩包](https://github.com/MrNine-Jiu/yunagizaka/archive/refs/heads/main.zip)，完整解压后，用浏览器打开 `镜头笔记.html`。在时间轴上选一个标记，切换步速、机位高度、焦距、对焦距离和转头角度。也可以单独听列车、街声或脚步。请保留同级的 `成片`、`试映` 和 `制作` 目录。

**想从脚本重建**　先将项目复制一份，再按[制作手记](制作/制作手记.md#如何重建与渲染)操作。重建脚本会写入同名工程。场景围绕这条行走路线搭建，楼房背面、楼梯底部和车厢深处保留了简化结构。

<a id="notes"></a>

## 制作资料

### 01　场景与构图

[场景制作指南](夕凪坂%20·%20Blender%20电影级场景制作指南.md) · [完整项目提示词](夕凪坂%20·%20Blender%20电影级场景制作指南.md#09-完整项目提示词)

先用白模试走两秒，看看雨棚灯带和地面黄线是否指向同一个消失点。定好构图，再细做近处的瓶盖和价签。

### 02　机位与动作

[逐帧机位表](制作/逐帧机位.csv) · [榉树修改前后](试映/修改对照/榉树同机位前后对照.png) · [树梢风动](试映/修改对照/榉树风动%20·%20固定机位4秒.mp4)

机位表记录了 1,050 帧的镜头参数。对照第 909 帧的两版街树，再看四秒固定机位，分辨侧枝的摆动和叶尖的轻颤。

### 03　声音与放映

[现场录音来源](制作/现场录音来源.md) · [分轨与混音](制作/音轨/) · [放映与工程说明](放映与工程说明.md)

九份现场录音剪成三条分轨。单听脚步和风铃，跟着[时间表](制作/音轨/脚步与风铃.csv)能数出 29 次落脚。放映说明收录了八个时间轴标记。

<a id="render"></a>

## 渲染手记

> 你在站台吹了 35 秒的晚风，我的笔记本吹了 5 小时 45 分 54 秒的热风。

这段时间只计算 RTX 5060 Laptop 渲染 1,050 帧画面的用时。Cycles 先输出半精度 OpenEXR，随后由 Python 和 FFmpeg 合成片头片尾、混入 48 kHz 立体声，分别导出 4K 和 1080p。

逐帧 EXR 约占 24.69 GB，仓库里保留了[重新渲染和编码的步骤](制作/制作手记.md#如何重建与渲染)。[正式发布页](https://github.com/MrNine-Jiu/yunagizaka/releases/tag/v1.0.0)提供定稿工程、两版正片和文件校验值。

<p align="center"><a href="成片/剧照总览.jpg"><img src="成片/剧照总览.jpg" width="100%" alt="夕凪坂八张剧照，按镜头顺序从站台起步到远塔与风铃"></a></p>
