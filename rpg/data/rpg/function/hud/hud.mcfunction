# 动作栏让位（fix_actionbar.py）：别处直接写了动作栏，这 40 刻里不重画，免得一闪就被盖掉
scoreboard players add @s rpg_hud_hold 0
execute if score @s rpg_hud_hold matches 1.. run return run scoreboard players remove @s rpg_hud_hold 1
# 新手开局的黑屏里不画状态栏（add_onboard.py）
execute if entity @s[tag=rpg.ob.hold] run return 0
# 序章里由 rpg:prologue/player/hud 绘制状态栏（add_prologue.py）
execute if entity @s[tag=rpg.pr] run return 0
# 玩家面板的个人 HUD 开关：状态仍正常结算，只跳过屏幕绘制。
execute if entity @s[tag=rpg.panel.hud_off] run scoreboard players add @s rpg_hud_t 0
execute if entity @s[tag=rpg.panel.hud_off] run scoreboard players add @s rpg_hud_mt 0
execute if entity @s[tag=rpg.panel.hud_off] run scoreboard players add @s rpg_hud_dmt 0
execute if entity @s[tag=rpg.panel.hud_off,scores={rpg_hud_t=1..}] run scoreboard players remove @s rpg_hud_t 1
execute if entity @s[tag=rpg.panel.hud_off,scores={rpg_hud_mt=1..}] run scoreboard players remove @s rpg_hud_mt 1
execute if entity @s[tag=rpg.panel.hud_off,scores={rpg_hud_dmt=1..}] run scoreboard players remove @s rpg_hud_dmt 1
execute if entity @s[tag=rpg.panel.hud_off] run return 0

# 屏幕下方唯一的 actionbar 出口。技能不再各写各的 —— 它们只更新
# rpg_hud / rpg_hud_p 并把 rpg_hud_t 顶到 3，这里按优先级挑一条渲染。
# 蓄力条永远压过状态条；蓄力一结束，状态条自己就回来了。

# 先把占用计时器坐实。scores= 只认已经存在的分数，没有这一行，
# 从没蓄过力的玩家过不了下面 rpg_hud_t=..0 那一关，状态条永远不显示。
scoreboard players add @s rpg_hud_t 0
scoreboard players add @s rpg_hud_mt 0
data modify storage rpg:hud r set value '{"text":""}'
execute if entity @s[tag=rpg.seal.carrier] run function rpg:inquest/seal/hud

# 提示的寿命照常递减，哪怕这一刻正被蓄力条压着 ——
# 否则蓄力一结束，会弹出一条早就该消失的提示。
execute if entity @s[scores={rpg_hud_mt=1..}] run scoreboard players remove @s rpg_hud_mt 1
scoreboard players add @s rpg_hud_dmt 0
execute if entity @s[scores={rpg_hud_dmt=1..}] run scoreboard players remove @s rpg_hud_dmt 1

execute if entity @s[scores={rpg_ex_hud_t=1..}] run return run function rpg:inquest/hud/actionbar

execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=1}] run function rpg:hud/s1
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=2}] run function rpg:hud/s2
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=3}] run function rpg:hud/s3
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=4}] run function rpg:hud/s4
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=5}] run function rpg:hud/s5
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=6}] run function rpg:hud/s6
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=7}] run function rpg:hud/s7
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=8}] run function rpg:hud/s8
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=9}] run function rpg:hud/s9

# legacy-advanced HUD
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=10}] run function rpg:hud/s10
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=11}] run function rpg:hud/s11
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=12}] run function rpg:hud/s12
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=13}] run function rpg:hud/s13
execute if entity @s[scores={rpg_hud_t=1..,rpg_hud=14}] run function rpg:hud/s14

# 没有技能占用时才轮到持续状态行。魔化（或圣痕）与契约冷却在那一行里
# **并排**显示 —— 它们都是状态，不该互相顶掉。

# 没有蓄力占着的时候，才轮到一次性提示（40 刻）
execute if entity @s[scores={rpg_hud_t=..0,rpg_hud_mt=1..}] run function rpg:hud/msg

# 提示也没有，才是持续状态行
execute if entity @s[tag=rpg.art.on,scores={rpg_hud_t=..0,rpg_hud_mt=..0}] run return run function rpg:arts/hud
execute if entity @s[scores={rpg_hud_t=..0,rpg_hud_mt=..0}] run function rpg:hud/status

execute if entity @s[scores={rpg_hud_t=1..}] run scoreboard players remove @s rpg_hud_t 1
