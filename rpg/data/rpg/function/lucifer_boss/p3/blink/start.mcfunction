scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 33
scoreboard players set @s rpg_lub_t 0
function rpg:lufinal/fx/blink/out
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/burrow
data merge entity @s {NoAI:1b,Invulnerable:1b}
kill @e[type=minecraft:marker,tag=rpg.lub.btgt]
# 目标优先选最远玩家身后 3 格，若无则选场上裂隙或坑心
execute if entity @e[tag=rpg.unit.f,distance=..58] at @e[tag=rpg.unit.f,distance=..58,limit=1,sort=furthest] rotated as @e[tag=rpg.unit.f,distance=..58,limit=1,sort=furthest] positioned ^ ^ ^-3 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.btgt"]}
execute unless entity @e[type=minecraft:marker,tag=rpg.lub.btgt] if entity @e[type=minecraft:marker,tag=rpg.lub.rift_mk] at @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1,sort=random] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.btgt"]}
execute unless entity @e[type=minecraft:marker,tag=rpg.lub.btgt] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.btgt"]}
