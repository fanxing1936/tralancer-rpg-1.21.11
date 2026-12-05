# 补扣易伤/增伤部分：#dd * (#v - 100) / 100（钳制 >= 1.0 血，不跨段）
scoreboard players operation #r rpg_lub = #v rpg_lub
scoreboard players remove #r rpg_lub 100
scoreboard players operation #dd rpg_lub *= #r rpg_lub
scoreboard players set #k rpg_lub 100
scoreboard players operation #dd rpg_lub /= #k rpg_lub
execute store result score #h rpg_lub run data get entity @s Health 10
scoreboard players operation #h rpg_lub -= #dd rpg_lub
execute if score #h rpg_lub matches ..10 run scoreboard players set #h rpg_lub 10
execute store result entity @s Health float 0.1 run scoreboard players get #h rpg_lub
