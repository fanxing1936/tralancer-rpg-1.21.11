scoreboard players set #st_saul rpg_bg 0
scoreboard players set #nat_saul rpg_bg 0
scoreboard players set #h_saul rpg_bg 0
execute if score #q1_saul rpg_bg matches 1.. run scoreboard players set #qw_saul rpg_bg 60
execute if score #q1_saul rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_saul rpg_bg = #qwait_ov rpg_bg
