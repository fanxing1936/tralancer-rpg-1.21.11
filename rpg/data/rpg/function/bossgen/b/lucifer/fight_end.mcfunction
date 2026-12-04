scoreboard players set #st_lucifer rpg_bg 0
scoreboard players set #nat_lucifer rpg_bg 0
scoreboard players set #h_lucifer rpg_bg 0
execute if score #q1_lucifer rpg_bg matches 1.. run scoreboard players set #qw_lucifer rpg_bg 60
execute if score #q1_lucifer rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_lucifer rpg_bg = #qwait_ov rpg_bg
