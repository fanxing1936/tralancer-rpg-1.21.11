scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 45
scoreboard players set @s rpg_lub_t 0
tp @s @e[type=minecraft:marker,tag=rpg.lub.center,limit=1]
data merge entity @s {NoAI:1b,Invulnerable:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/void_pool
function rpg:lufinal/fx/pool/sink
# 污染没有尽头：每次用虚空池半径 +2（4 -> 12）
execute if score #pool_r rpg_lub matches ..10 run function rpg:lucifer_boss/p4/pool/grow
