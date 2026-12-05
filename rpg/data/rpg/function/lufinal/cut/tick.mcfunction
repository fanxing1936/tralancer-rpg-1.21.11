# 过场中每刻：按段分派；每 10 刻重新附身（旁观者按潜行会脱离）
execute if score #cut rpg_lufinal matches 1 run function rpg:lufinal/cut/a/tick
execute if score #cut rpg_lufinal matches 2 run function rpg:lufinal/cut/b/tick
execute if score #cut rpg_lufinal matches 3 run function rpg:lufinal/cut/c/tick
execute if score #cut rpg_lufinal matches 4 run function rpg:lufinal/cut/d/tick
scoreboard players add #ct rpg_lufinal 1
execute if predicate rpg:lufinal/every10 as @a[tag=rpg.luf.cut,gamemode=spectator] run spectate @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] @s
execute as @a[tag=rpg.luf.cut,scores={rpg_luf_skip=1..}] run function rpg:lufinal/cut/skip_vote
