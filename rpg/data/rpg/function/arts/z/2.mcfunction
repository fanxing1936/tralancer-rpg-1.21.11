execute if score @s rpg_art_zl matches 8 as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..5] at @s run function rpg:arts/p/dg_h1s
execute if score @s rpg_art_zl matches 1.. as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..5] at @s run function rpg:arts/p/dg_h1v
execute if score @s rpg_art_zl matches 0 run playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 1 1.4
execute if score @s rpg_art_zl matches 0 run playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 1 1.2
execute if score @s rpg_art_zl matches 0 run execute positioned ^ ^0 ^0.0 run function rpg:arts/p/dg_h1x/go
