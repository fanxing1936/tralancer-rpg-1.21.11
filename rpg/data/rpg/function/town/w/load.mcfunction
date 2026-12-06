scoreboard objectives add rpg_tw dummy
execute unless score #busy rpg_tw matches 0.. run scoreboard players set #busy rpg_tw 0
execute unless score #sv rpg_tw matches 1.. run function rpg:town/w/sv/start
