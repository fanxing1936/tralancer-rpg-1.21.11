execute store result score #n rpg_tw run data get entity @s data.n
execute store result score #hc rpg_tw run execute positioned ~-128 -64 ~-128 run execute if entity @e[type=minecraft:marker,tag=rpg.tw.r.h,dx=256,dy=1100,dz=256]
scoreboard players add @s rpg_tw 1
execute if score #hc rpg_tw < #n rpg_tw if score @s rpg_tw matches ..9 run return 0
function rpg:town/w/go
