scoreboard players operation #d rpg_art = @s rpg_art_mt
scoreboard players set @s rpg_art_mt 0
scoreboard players set #m rpg_art 3
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #10 rpg_art
execute if score #d rpg_art matches 1.. as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..3.5,limit=1,sort=nearest] at @s run function rpg:arts/p/mc_h2/rh
