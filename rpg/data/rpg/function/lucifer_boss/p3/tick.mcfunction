# 同步模型 rig 位置与朝向
tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0
scoreboard players add @s rpg_lub_c 1
execute if score @s rpg_lub_st matches 1 run return run function rpg:lucifer_boss/p3/skill_tick
execute if score @s rpg_lub_st matches 2 run return run function rpg:lucifer_boss/p3/digest/tick
# 空闲爬行：每 10 刻留下侵染痕（持续 8 秒，踩上去缓慢）
scoreboard players operation #m rpg_lub = #tick rpg_lub
scoreboard players set #k rpg_lub 10
scoreboard players operation #m rpg_lub %= #k rpg_lub
execute if score #m rpg_lub matches 0 run function rpg:lucifer_boss/p3/trail/drop
execute if score @s rpg_lub_mc matches 1.. run scoreboard players remove @s rpg_lub_mc 1
execute if score @s rpg_lub_cd matches 1.. run scoreboard players remove @s rpg_lub_cd 1
# 优先检查七罪合奏大招血线（750 / 500 / 250）或时钟 50s（1000 刻）
scoreboard players set #ult rpg_lub 0
execute if score @s rpg_lub_h matches ..750 unless entity @s[tag=rpg.lub.u1] run scoreboard players set #ult rpg_lub 1
execute if score @s rpg_lub_h matches ..500 unless entity @s[tag=rpg.lub.u2] run scoreboard players set #ult rpg_lub 2
execute if score @s rpg_lub_h matches ..250 unless entity @s[tag=rpg.lub.u3] run scoreboard players set #ult rpg_lub 3
execute if score #ult rpg_lub matches 0 if score @s rpg_lub_c matches 1000.. run scoreboard players set #ult rpg_lub 9
execute if score #ult rpg_lub matches 1.. run return run function rpg:lucifer_boss/p3/duet/start
# 近战扑击
execute if score @s rpg_lub_mc matches ..0 if entity @e[tag=rpg.unit.f,distance=..4.5] run return run function rpg:lucifer_boss/p3/pounce/start
# 轮换主动招式
execute if score @s rpg_lub_cd matches ..0 if entity @e[tag=rpg.unit.f,distance=..58] run function rpg:lucifer_boss/p3/pick
