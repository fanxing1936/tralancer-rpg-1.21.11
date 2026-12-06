# 老存档里正打着的载体还没有虚拟血池：按当前真血起算
execute unless score @s rpg_lub_v matches -2147483648.. store result score @s rpg_lub_v run data get entity @s Health 10
execute store result score #r rpg_lub run data get entity @s Health 10
scoreboard players set #l rpg_lub 10000
scoreboard players operation #l rpg_lub -= #r rpg_lub
scoreboard players operation @s rpg_lub_v -= #l rpg_lub
execute unless score #l rpg_lub matches 0 run data merge entity @s {Health:1000f}
execute if score @s rpg_lub_v matches 10001.. run scoreboard players set @s rpg_lub_v 10000
scoreboard players operation @s rpg_lub_h = @s rpg_lub_v
scoreboard players set #k rpg_lub 10
scoreboard players operation @s rpg_lub_h /= #k rpg_lub
function rpg:lucifer_boss/bar
