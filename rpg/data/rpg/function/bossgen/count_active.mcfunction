scoreboard players set #active_nat rpg_bg 0
execute if score #nat_saul rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_saul rpg_bg matches 1..4 if score #via_saul rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
execute if score #nat_jacques rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_jacques rpg_bg matches 1..4 if score #via_jacques rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
execute if score #nat_pope rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_pope rpg_bg matches 1..4 if score #via_pope rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
execute if score #nat_usurper rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_usurper rpg_bg matches 1..4 if score #via_usurper rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
execute if score #nat_michael rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_michael rpg_bg matches 1..4 if score #via_michael rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
execute if score #nat_lucifer rpg_bg matches 1 run scoreboard players add #active_nat rpg_bg 1
execute if score #st_lucifer rpg_bg matches 1..4 if score #via_lucifer rpg_bg matches 1..3 run scoreboard players add #active_nat rpg_bg 1
