#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真人感改写 · 自测脚本

真实运行 humanize_check.py 并断言：
1. AI 味示例文本评分明显高于真人感示例文本
2. 套话词能被检出
3. --json 输出可解析且含评分字段
4. 空文本/短文本不崩溃
5. 子命令 --help 正常

全部通过打印「全部通过」退出码 0；失败退出码非 0。
"""

import json
import subprocess
import sys
from pathlib import Path

脚本目录 = Path(__file__).resolve().parent
检测脚本 = 脚本目录 / "humanize_check.py"

AI味文本 = (
    "在当今社会，随着科技的发展，人工智能已经扮演着重要角色。"
    "值得注意的是，人工智能不仅能够提高工作效率，而且能够为我们的生活带来诸多便利。"
    "首先，人工智能可以处理大量的数据。其次，人工智能可以提供个性化的服务。"
    "最后，人工智能还可以帮助我们做出更加明智的决策。综上所述，人工智能具有重要意义，"
    "我们应该深入了解它，积极拥抱它带来的美好未来。让我们一起开启新篇章，"
    "共同迎接这个充满机遇的时代。希望本文对你有所帮助，欢迎留言讨论。"
)

真人感文本 = (
    "我上周把用了三年的旧手机换了。不是坏了，是拍照总糊，晚上拍孩子老是拖影。"
    "新手机到手第一天，我就带它去了楼下菜市场，拍了张摊主递葱的照片——手是动的，"
    "葱叶居然没糊。就这一张，我觉得这钱没白花。\n\n"
    "当然也有不满意的地方。充电还是慢，洗个澡的功夫才充了三成。"
    "不过话说回来，我这种一天两充的人，也习惯了。反正，适合自己就行。"
)

失败列表 = []


def 运行命令(参数列表):
    return subprocess.run(
        [sys.executable, str(检测脚本)] + 参数列表,
        capture_output=True, text=True, timeout=60,
    )


def 断言(条件, 名称, 详情=""):
    if 条件:
        print(f"  [通过] {名称}")
    else:
        print(f"  [失败] {名称} {详情}")
        失败列表.append(名称)


def 主函数():
    print("真人感改写 · 自测开始")
    print("-" * 50)

    # 测试 1：--json 输出可解析且含评分字段（同时取 AI 味文本评分）
    print("测试 1：--json 输出可解析且含评分字段")
    结果 = 运行命令(["check", "--text", AI味文本, "--json"])
    断言(结果.returncode == 0, "check --json 退出码为 0", f"实际退出码 {结果.returncode}")
    AI味评分 = None
    AI味数据 = None
    try:
        AI味数据 = json.loads(结果.stdout)
        断言(True, "JSON 可解析")
    except json.JSONDecodeError as 错误:
        断言(False, "JSON 可解析", str(错误))
    if AI味数据 is not None:
        断言("AI味评分" in AI味数据, "JSON 含 AI味评分 字段")
        断言(isinstance(AI味数据.get("AI味评分"), (int, float)), "AI味评分 为数值")
        断言(0 <= AI味数据.get("AI味评分", -1) <= 100, "AI味评分 在 0-100 之间")
        AI味评分 = AI味数据.get("AI味评分")

    # 测试 2：套话词能被检出
    print("测试 2：套话词能被检出")
    if AI味数据 is not None:
        套话命中 = AI味数据.get("套话命中", {})
        断言(len(套话命中) > 0, "套话命中非空", f"实际 {套话命中}")
        断言("值得注意的是" in 套话命中, "检出「值得注意的是」")
        断言("综上所述" in 套话命中, "检出「综上所述」")
        断言(AI味数据.get("三段式结构") is True, "检出三段式结构")

    # 测试 3：真人感文本评分明显低于 AI 味文本
    print("测试 3：真人感文本评分明显低于 AI 味文本")
    结果 = 运行命令(["check", "--text", 真人感文本, "--json"])
    真人评分 = None
    try:
        真人数据 = json.loads(结果.stdout)
        真人评分 = 真人数据.get("AI味评分")
        断言(True, "真人感文本 JSON 可解析")
    except json.JSONDecodeError as 错误:
        断言(False, "真人感文本 JSON 可解析", str(错误))
    if AI味评分 is not None and 真人评分 is not None:
        print(f"  AI 味示例评分：{AI味评分}，真人感示例评分：{真人评分}")
        断言(真人评分 < AI味评分, "真人感评分低于 AI 味评分",
             f"真人 {真人评分} vs AI味 {AI味评分}")
        断言(AI味评分 - 真人评分 >= 20, "两者差距至少 20 分（明显区分）",
             f"实际差距 {AI味评分 - 真人评分}")

    # 测试 4：空文本不崩溃
    print("测试 4：空文本不崩溃")
    结果 = 运行命令(["check", "--text", " ", "--json"])
    断言(结果.returncode == 0, "空文本退出码为 0", f"实际退出码 {结果.returncode}，stderr：{结果.stderr[:200]}")
    try:
        数据 = json.loads(结果.stdout)
        断言(数据.get("AI味评分") == 0, "空文本评分为 0", f"实际 {数据.get('AI味评分')}")
    except json.JSONDecodeError:
        断言(False, "空文本 JSON 可解析")

    # 测试 5：短文本不崩溃
    print("测试 5：短文本不崩溃")
    结果 = 运行命令(["check", "--text", "你好。"])
    断言(结果.returncode == 0, "短文本退出码为 0", f"实际退出码 {结果.returncode}")
    断言("AI 味评分" in 结果.stdout, "短文本报告含评分")

    # 测试 6：文件输入模式
    print("测试 6：文件输入模式")
    临时文件 = 脚本目录 / "_自测临时文本.txt"
    try:
        临时文件.write_text(AI味文本, encoding="utf-8")
        结果 = 运行命令(["check", str(临时文件), "--json"])
        断言(结果.returncode == 0, "文件模式退出码为 0")
        数据 = json.loads(结果.stdout)
        断言(数据.get("AI味评分", 0) > 0, "文件模式评分大于 0")
    finally:
        if 临时文件.exists():
            临时文件.unlink()

    # 测试 7：demo 子命令
    print("测试 7：demo 子命令")
    结果 = 运行命令(["demo"])
    断言(结果.returncode == 0, "demo 退出码为 0")
    断言("AI 味示例" in 结果.stdout and "真人感示例" in 结果.stdout, "demo 输出含两组演示")

    # 测试 8：--help
    print("测试 8：子命令 --help")
    for 参数列表 in [["--help"], ["check", "--help"], ["demo", "--help"]]:
        结果 = 运行命令(参数列表)
        断言(结果.returncode == 0, f"{' '.join(参数列表)} 退出码为 0")

    # 测试 9：中文报告模式含关键内容
    print("测试 9：中文报告内容完整性")
    结果 = 运行命令(["check", "--text", AI味文本])
    for 关键词 in ["AI 味检测报告", "AI 味评分", "分项得分", "命中明细", "改进建议"]:
        断言(关键词 in 结果.stdout, f"报告含「{关键词}」")

    print("-" * 50)
    if 失败列表:
        print(f"自测未通过：{len(失败列表)} 项失败（{'、'.join(失败列表)}）")
        return 1
    print("全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(主函数())
