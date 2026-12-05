scoreboard players set @s rpg_lub_st 2
scoreboard players set @s rpg_lub_sk 0
scoreboard players set @s rpg_lub_t 80
tag @s add rpg.lub.digest
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/stagger
function rpg:lufinal/fx/digest/on
execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..96] run function rpg:lufinal/say/u11
