scoreboard players set #r rpg_art 6
execute if score #air rpg_art matches 1 run function rpg:arts/p/ax_s1/step
execute unless score #air rpg_art matches 1 rotated ~ 0 run function rpg:arts/p/ax_s1/step
execute positioned as @s run function rpg:arts/p/ax_s1/end
