scoreboard players set #st_pope rpg_bg 0
scoreboard players set #nat_pope rpg_bg 0
scoreboard players set #h_pope rpg_bg 0
execute if score #q1_pope rpg_bg matches 1.. run scoreboard players set #qw_pope rpg_bg 60
execute if score #q1_pope rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_pope rpg_bg = #qwait_ov rpg_bg
