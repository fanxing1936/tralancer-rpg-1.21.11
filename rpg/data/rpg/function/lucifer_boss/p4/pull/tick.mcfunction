scoreboard players operation #m rpg_lub = @s rpg_lub_t
scoreboard players set #k rpg_lub 2
scoreboard players operation #m rpg_lub %= #k rpg_lub
# 每 2 刻把玩家往池心拉（米迦勒 4 生效时力度减半）
execute if score @s rpg_lub_t matches 1..100 if score #m4_active rpg_lub matches 0 if score #m rpg_lub matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[tag=rpg.unit.f,distance=2..58] at @s run function rpg:lucifer_boss/p4/pull/drag_full
execute if score @s rpg_lub_t matches 1..100 if score #m4_active rpg_lub matches 1 if score #m rpg_lub matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[tag=rpg.unit.f,distance=2..58] at @s run function rpg:lucifer_boss/p4/pull/drag_half
# 外圈爆炸预警：普通提前 20 刻（1s），米迦勒 4 提前 40 刻（2s = 提前 1s 标出）
execute if score @s rpg_lub_t matches 5 if score #m4_active rpg_lub matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lucifer_boss/p4/pull/mark_wave
execute if score @s rpg_lub_t matches 25 if score #m4_active rpg_lub matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lucifer_boss/p4/pull/mark_wave
execute if score @s rpg_lub_t matches 45 if score #m4_active rpg_lub matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lucifer_boss/p4/pull/mark_wave
execute if score @s rpg_lub_t matches 65 if score #m4_active rpg_lub matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lucifer_boss/p4/pull/mark_wave
# 期间刷不受拉扯的末影螨（每 25 刻 1 只，严格遵守上限 10）
execute if score @s rpg_lub_t matches 25 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~18 ~ ~ run function rpg:lucifer_boss/p4/scatter/one_norm
execute if score @s rpg_lub_t matches 50 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-18 ~ ~ run function rpg:lucifer_boss/p4/scatter/one_norm
execute if score @s rpg_lub_t matches 75 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~ ~ ~18 run function rpg:lucifer_boss/p4/scatter/one_norm
execute if score @s rpg_lub_t matches 105.. run function rpg:lucifer_boss/p4/pull/end
