execute store result score #rg_hp rpg_art run data get entity @s Health
scoreboard players set #rg_pay rpg_art 0
execute if score #rg_hp rpg_art matches 9.. run scoreboard players set #rg_pay rpg_art 1
execute if score #rg_pay rpg_art matches 1 run damage @s 3 minecraft:magic
playsound minecraft:entity.ender_dragon.flap player @a[distance=..16] ~ ~ ~ 0.6 1.7
playsound minecraft:item.trident.throw player @a[distance=..16] ~ ~ ~ 1 0.7
function rpg:arts/p/sp_k5l/go
