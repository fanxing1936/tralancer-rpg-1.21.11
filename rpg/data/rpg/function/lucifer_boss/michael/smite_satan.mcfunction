execute store result score #h rpg_lub run data get entity @s Health 10
scoreboard players remove #h rpg_lub 600
execute if score #h rpg_lub matches ..10 run scoreboard players set #h rpg_lub 10
execute store result entity @s Health float 0.1 run scoreboard players get #h rpg_lub
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/stagger
function rpg:lucifer_boss/read_hp
