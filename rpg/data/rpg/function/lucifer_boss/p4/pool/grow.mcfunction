scoreboard players add #pool_r rpg_lub 2
execute if score #pool_r rpg_lub matches 13.. run scoreboard players set #pool_r rpg_lub 12
execute store result storage rpg:lub_m m.r int 1 run scoreboard players get #pool_r rpg_lub
execute store result storage rpg:lub_m m.n int 1 run scoreboard players get #pool_r rpg_lub
function rpg:lufinal/fx/pool/radius with storage rpg:lub_m m
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..96] run function rpg:lufinal/say/u12 with storage rpg:lub_m m
