"""10 秒样片：为什么 AI 越强，回答反而越慢？"""
import os
import sys
import math

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "vibe-knowledge-video", "scripts")))
import vkit
from vkit import *

DUR = 10.0
MUSIC = os.path.join(os.path.dirname(__file__), "..", "vibe-knowledge-video", "assets", "bgm.m4a")
WATERMARK = "◎ 知识大赏 · AI"

SUBS = [
    (0.15, 2.10, "为什么 AI 越强，回答反而越慢？"),
    (2.25, 4.70, "你看到的是一句话，背后可能不止一步。"),
    (4.85, 7.10, "它先把问题拆成可以处理的任务。"),
    (7.25, 9.70, "需要资料时，它会去调用工具。"),
]

_nodes = [(520, 510), (960, 390), (960, 630), (1400, 510)]


def node(cv, x, y, title, sub, a, active=False):
    outline = GOLD_L if active else sc(GOLD, 0.55)
    fill = sc((32, 28, 22), 0.95) if active else sc((20, 19, 16), 0.9)
    rect(cv, x - 150, y - 58, x + 150, y + 58, fill=fill, outline=outline, w=1.4, a=a, r=8)
    rich(cv, [(title, GOLD_L if active else CREAM, 28, 'song', active)], x, y - 8, 'm', a)
    rich(cv, [(sub, DIM, 16, 'song')], x, y + 28, 'm', a)


def hook(cv, t):
    a = window(t, 0.0, 2.2, 0.2, 0.35)
    pulse = 1 + 0.08 * math.sin(t * 8)
    ellipse(cv, 960, 430, 122 * pulse, outline=GOLD, w=2, a=a, fill=sc((30, 25, 18), 0.5))
    ellipse(cv, 960, 430, 12, fill=GOLD_L, a=a)
    line(cv, [(960, 430), (960, 720)], sc(GOLD, 0.45), 1, a)
    rich(cv, [("AI", GOLD_L, 56, 'geo', True)], 960, 448, 'm', a)
    rich(cv, [("请求进入", DIM, 18, 'song')], 960, 770, 'm', a)


def split(cv, t):
    a = window(t, 2.1, 5.0, 0.3, 0.3)
    p = ease((t - 2.1) / 1.1)
    x0, y0 = 960, 430
    for i, (x, y) in enumerate(_nodes):
        line(cv, [(x0, y0), (lerp(x0, x, p), lerp(y0, y, p))], GOLD, 1.8, a, glow=0.9)
        if p > 0.55:
            node(cv, x, y, ["规划", "检索", "工具", "校验"][i], ["拆解问题", "查找资料", "执行任务", "检查结果"][i], a, i == 2)
    ellipse(cv, x0, y0, 20, fill=GOLD_L, a=a, outline=GOLD_L, w=1)


def tool_call(cv, t):
    a = window(t, 4.85, 10.0, 0.3, 0.5)
    p = ease((t - 4.85) / 2.0)
    node(cv, 420, 500, "问题", "用户输入", a, False)
    node(cv, 960, 500, "规划", "决定下一步", a, True)
    node(cv, 1500, 500, "工具", "搜索 / 代码", a, True)
    line(cv, [(570, 500), (810, 500)], GOLD, 2, a, glow=0.7)
    line(cv, [(1110, 500), (1350, 500)], GOLD, 2, a, glow=0.7)
    dot_x = 570 + 780 * p
    ellipse(cv, dot_x, 500, 14, fill=GOLD_L, a=a, outline=GOLD_L, w=1)
    if t > 7.0:
        back = ease((t - 7.0) / 1.3)
        line(cv, [(1500, 560), (960, 700), (420, 560)], GOLD_L, 1.4, a * back, glow=0.8)
        rich(cv, [("结果回到模型", GOLD_L, 20, 'song', True)], 960, 770, 'm', a * back)


SCENES = [
    (0.0, 2.1, hook),
    (2.1, 4.85, split),
    (4.85, DUR, tool_call),
]


def sound(m):
    m.riser(0.0, 1.8, 0.15, 80, 360)
    m.boom(2.0, 0.32, 45, 1.5)
    for t, hz in ((2.5, 360), (3.0, 430), (3.5, 510), (4.0, 610)):
        m.blip(t, hz, 0.09)
    m.blip(5.15, 480, 0.12)
    m.blip(7.15, 640, 0.14)
    m.shimmer(8.45, 0.12, 2.5)


if __name__ == '__main__':
    vkit.main(__file__)
