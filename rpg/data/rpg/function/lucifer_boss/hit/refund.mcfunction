# 退回减伤部分：#dd * (100 - #v) / 100（单位 0.1 血）
scoreboard players set #r rpg_lub 100
scoreboard players operation #r rpg_lub -= #v rpg_lub
scoreboard players operation #dd rpg_lub *= #r rpg_lub
scoreboard players set #k rpg_lub 100
scoreboard players operation #dd rpg_lub /= #k rpg_lub
execute store result score #h rpg_lub run data get entity @s Health 10
scoreboard players operation #h rpg_lub += #dd rpg_lub
execute if score #h rpg_lub matches 10000.. run scoreboard players set #h rpg_lub 10000
execute store result entity @s Health float 0.1 run scoreboard players get #h rpg_lub
