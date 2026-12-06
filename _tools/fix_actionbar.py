# -*- coding: utf-8 -*-
"""动作栏让位（用户 2026-12-06「actionbar 会互相冲突」）。

    python fix_actionbar.py ../rpg

屏幕下方的动作栏全包只有一行，由 rpg:hud/hud（add_exorcism.py）每刻重画：蓄力条、一次性提示（消息槽）、
魔化 / 契约冷却状态行。可是很多系统（终战提示、城镇、探索、BOSS 生成、失乐园、PvP……）直接写
`title … actionbar`，下一刻就被 HUD 重画盖掉，看起来一闪而过、互相打架。

做法：构建最后一步统一处理，不逐个改生成器——
* 每条直接写动作栏的命令前面补一句「让位」：被写的玩家 rpg_hud_hold = 40（2 秒）；
* rpg:hud/hud 开头：让位计时没走完就不画，只倒计时。
HUD 自己的渲染（hud/、inquest/hud/、arts/hud、序章自己的状态栏）不补。重复运行不会重复插入。
"""
import io
import json
import os
import re
import sys

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
FUNC = os.path.join(DP, "data", "rpg", "function")
HOLD = 40
OBJ = "rpg_hud_hold"
MARK = "# 动作栏让位（fix_actionbar.py）"
SKIP = ("hud/", "inquest/hud/", "arts/hud")
TITLE = re.compile(r"(^|\s|run )title (@[a-z])")


def selector_at(line, i):
    """line[i:] 以 @x 开头：返回选择器全文（含嵌套的 [] 与 {}）。"""
    j = i + 2
    if j < len(line) and line[j] == "[":
        depth = 0
        while j < len(line):
            c = line[j]
            if c in "[{":
                depth += 1
            elif c in "]}":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
            elif c == '"':
                j = line.index('"', j + 1)
            j += 1
    return line[i:j]


def hold_line(line):
    m = TITLE.search(line)
    if not m:
        return None
    sel_at = m.start(2)
    sel = selector_at(line, sel_at)
    rest = line[sel_at + len(sel):].lstrip()
    if not rest.startswith("actionbar"):
        return None
    pre = line[:m.start(2) - len("title ")]
    pre = pre.replace("return run ", "")
    new = "%sscoreboard players set %s %s %d" % (pre, sel, OBJ, HOLD)
    if new.startswith("$") and "$(" not in new:
        new = new[1:]
    return new


def main():
    patched = files = 0
    for root, _d, names in os.walk(FUNC):
        for name in names:
            if not name.endswith(".mcfunction"):
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, FUNC).replace(os.sep, "/")
            if rel.startswith(SKIP) or re.match(r"prologue[^/]*/player/hud", rel):
                continue
            with io.open(path, encoding="utf-8") as fh:
                lines = fh.read().split("\n")
            if not any("actionbar" in ln for ln in lines):
                continue
            out, changed = [], False
            for ln in lines:
                if not ln.lstrip().startswith("#") and "actionbar" in ln:
                    new = hold_line(ln)
                    if new and (not out or out[-1] != new):
                        out.append(new)
                        changed = True
                        patched += 1
                out.append(ln)
            if changed:
                files += 1
                with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write("\n".join(out))
    # HUD 开头：让位计时没走完就不画
    hud = os.path.join(FUNC, "hud", "hud.mcfunction")
    with io.open(hud, encoding="utf-8") as fh:
        s = fh.read()
    if MARK not in s:
        s = "\n".join([MARK + "：别处直接写了动作栏，这 %d 刻里不重画，免得一闪就被盖掉" % HOLD,
                       "scoreboard players add @s %s 0" % OBJ,
                       "execute if score @s %s matches 1.. run return run scoreboard players remove @s %s 1" % (OBJ, OBJ),
                       ""]) + s
        with io.open(hud, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(s)
    # 计分项
    init = os.path.join(FUNC, "hud", "hold_init.mcfunction")
    with io.open(init, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("scoreboard objectives add %s dummy\n" % OBJ)
    tag = os.path.join(DP, "data", "minecraft", "tags", "function", "load.json")
    with io.open(tag, encoding="utf-8") as fh:
        doc = json.load(fh)
    if "rpg:hud/hold_init" not in doc["values"]:
        doc["values"].insert(0, "rpg:hud/hold_init")
        with io.open(tag, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    print("actionbar hold: %d writes in %d files now yield the HUD for %d ticks" % (patched, files, HOLD))


if __name__ == "__main__":
    main()
