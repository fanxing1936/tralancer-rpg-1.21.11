# 每刻：普查、激活排队、地基、土径
execute if score #sv rpg_tw matches 1 run function rpg:town/w/sv/tick
execute if score #sv rpg_tw matches 3 run function rpg:town/w/sv/tick3
scoreboard players set #did rpg_tw 0
execute as @e[type=minecraft:marker,tag=rpg.tw.fq] at @s if score #did rpg_tw matches 0 run function rpg:town/w/house
execute if score #busy rpg_tw matches 1 if score #did rpg_tw matches 0 run scoreboard players set #busy rpg_tw 2
execute if score #busy rpg_tw matches 2 run function rpg:town/w/pave_tick
scoreboard players add #wt rpg_tw 1
execute if score #wt rpg_tw matches 20.. run function rpg:town/w/second
