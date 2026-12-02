scoreboard players set #r rpg_art 22
execute facing entity @a[tag=rpg.art.me,limit=1] eyes positioned ^ ^ ^0.5 run function rpg:arts/p/dg_s5r/step
tag @e[tag=rpg.art.hit] remove rpg.art.hit
