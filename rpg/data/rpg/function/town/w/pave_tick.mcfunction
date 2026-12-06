execute unless entity @e[type=minecraft:marker,tag=rpg.tw.pave] run scoreboard players add #pt rpg_tw 1
execute if score #pt rpg_tw matches 600.. run return run function rpg:town/w/done_drop
scoreboard players set #pb rpg_tw 300
execute if score #pb rpg_tw matches 1.. as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function rpg:town/w/pave_p
execute if score #pb rpg_tw matches 1.. as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function rpg:town/w/pave_c
execute if score #pb rpg_tw matches 1.. as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function rpg:town/w/pave_g
execute if score #pb rpg_tw matches 1.. as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function rpg:town/w/pave_m
execute unless data storage rpg:town pv.P[0] unless data storage rpg:town pv.C[0] unless data storage rpg:town pv.G[0] unless data storage rpg:town pv.M[0] as @e[type=minecraft:marker,tag=rpg.tw.pave,limit=1] at @s run function rpg:town/w/done
