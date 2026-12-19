# Stellar V4 · 恒星粒子动效

蓝绿点阵构成一颗流动的恒星。前方的亮弧掠过星核，外层星尘逐渐散开，八圈光点沿不同速度的轨道旋转。点击星核，光波会从中心传到星云边缘。

![蓝绿点阵恒星的十二秒循环预览](preview/stellar.webp)

**[下载可交互的 HTML](https://github.com/Zhangdanyi-Lyra/stellar-particle-motion/raw/refs/heads/main/skills/stellar-particle-motion/assets/Stellar-v4-BlueGreen.html)** · [查看 Skill](skills/stellar-particle-motion/SKILL.md) · [生成脚本](skills/stellar-particle-motion/scripts/render.py)

下载 HTML 后用浏览器打开。动画可离线运行，无需安装依赖。上方预览为压缩的 12 秒循环，HTML 支持实时交互。

## 在 Codex 中使用

将 [stellar-particle-motion](skills/stellar-particle-motion) 整个目录复制到项目的 `.agents/skills/` 下，保留其中的 `assets`、`scripts` 和 `agents`。在项目中使用以下提示词。

> 用 $stellar-particle-motion 给作品集做一个蓝绿点阵恒星首屏。隐藏标注，保留网格和点击光波，16 秒循环，输出单文件 HTML。

## 直接生成

在仓库根目录用 Python 3 执行任意一条命令。脚本只使用标准库。

```sh
python3 skills/stellar-particle-motion/scripts/render.py stellar.html
python3 skills/stellar-particle-motion/scripts/render.py silver.html --mode silver
python3 skills/stellar-particle-motion/scripts/render.py hero.html --no-hud --speed 0.75
```

默认导出保留 V4 原文件。用 `--no-grid` 隐藏网格，`--title` 修改标签页标题，`--speed` 调节播放倍速。可用 `--help` 查看所有选项。

## 交互

| 操作 | 效果 |
| --- | --- |
| 移动指针 | 轻微改变视角 |
| 点按画面或回车 | 从星核发出光波 |
| B | 切换蓝绿点阵与银白粒子 |
| M | 切换蓝绿模式的追踪标注 |
| 空格、左右键 | 暂停或继续、逐帧查看 |
| R | 按导出时的默认设置重播 |

系统开启「减少动态效果」时，从静止首帧开始。点按画面即可播放。
