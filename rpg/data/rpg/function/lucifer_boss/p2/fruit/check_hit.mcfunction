execute store result score #ht rpg_lub run data get entity @s HurtTime 1
execute if score #ht rpg_lub matches 0 run return run tag @s remove rpg.lub.f_cd
execute if entity @s[tag=rpg.lub.f_cd] run return 0
tag @s add rpg.lub.f_cd
data merge entity @s {Health:100f}
scoreboard players add @s rpg_lub_hp 1
execute if score @s rpg_lub_hp matches 3.. run function rpg:lucifer_boss/p2/fruit/burst
