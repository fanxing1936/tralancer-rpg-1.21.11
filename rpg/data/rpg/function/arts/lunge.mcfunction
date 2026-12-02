execute if score #air rpg_art matches 1 rotated ~ 35 run function rpg:arts/p/lunge/go
execute unless score #air rpg_art matches 1 run function rpg:arts/p/lunge/go
playsound minecraft:entity.player.attack.strong player @a[distance=..16] ~ ~ ~ 0.5 1.3
