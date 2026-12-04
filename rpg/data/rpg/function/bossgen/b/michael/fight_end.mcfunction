scoreboard players set #st_michael rpg_bg 0
scoreboard players set #nat_michael rpg_bg 0
scoreboard players set #h_michael rpg_bg 0
execute if score #q1_michael rpg_bg matches 1.. run scoreboard players set #qw_michael rpg_bg 60
execute if score #q1_michael rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_michael rpg_bg = #qwait_ov rpg_bg
