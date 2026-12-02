# 1分钟以内短视频处理方案

[English](README.md)

把不超过 60 秒的中文短视频做成英文 MP4。沿用原片镜头和时长，把英文旁白写到每个动作能说完，再把英文字幕放回原中文字幕的位置。换配音时只处理原人声，保留锅铲声、下锅声和现场环境声。

胡萝卜炖鸡实例共 698 帧，竖屏，时长 23.27 秒。开场 **COOKING ALONE IN CHINA** 直接放在原有镜头里。示例包含 13 段台词、对应镜头时间和全大写无标点字幕的处理方式。[查看炖鸡实例](references/chicken-stew.md)

## 安装与调用

在 Codex 的技能目录安装已发布版本。

```sh
mkdir -p ~/.codex/skills
git clone --branch v1.0.0 --depth 1 https://github.com/superchaospc/one-minute-video-localization.git ~/.codex/skills/one-minute-video-localization
```

Claude Code 用户将目标目录换为 `~/.claude/skills/one-minute-video-localization`。打开新会话，附上视频文件或可访问的链接即可调用。

> 用 $one-minute-video-localization 处理这条胡萝卜炖鸡。英文旁白跟镜头走，只去掉原中文人声，留住锅里的声音。英文字幕全大写无标点，放回原位，保留原片时长。

制作需要可使用的配音音色、能去硬字幕的软件，以及对白分离工具或已经对齐的背景声轨。Wayne 的做菜系列沿用已配置的 ElevenLabs 专业克隆音色、Eleven v4 和固定纯音乐《Kitchen Groove》。其他使用者可以配置自己的音色和音乐。账号凭据和付费额度在本机设置。

## 随附工具

完整制作流程见 [SKILL.md](SKILL.md)。两支 Python 3.9+ 脚本可单独运行。

- `scripts/check_timeline.py` 调用 PATH 中的 FFprobe，核对显示尺寸、帧数、每帧显示时间及末帧结束时间。
- `scripts/speech_bed.py` 依赖 NumPy 与 SoundFile。输入原声 WAV、采样率和声道一致且逐样本对齐的去人声 WAV，以及复核过的人声时间区间。区间两端留出安静余量，默认淡化过渡 20 毫秒。区间外直接复制原声采样值；空列表保留整段原声。输出使用新文件名。

进入技能目录后运行以下命令，换成自己的素材路径。示例数字仅展示时间区间的 JSON 写法，单位为秒。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy soundfile
printf '%s\n' '[[2.50, 5.45], [5.55, 7.28]]' > speech-windows.json
.venv/bin/python scripts/speech_bed.py source.wav background.wav speech-windows.json kitchen.wav
python3 scripts/check_timeline.py source.mp4 final.mp4
```

将处理好的现场声与英文旁白、指定配乐混音。在导出的 MP4 中检查每段旁白的首词和尾词，听一下人声与烹饪声重叠的位置，并播放查看去字幕区域。只修声音时直接复制已验收的画面流。
