scoreboard players set #st_usurper rpg_bg 0
scoreboard players set #nat_usurper rpg_bg 0
scoreboard players set #h_usurper rpg_bg 0
execute if score #q1_usurper rpg_bg matches 1.. run scoreboard players set #qw_usurper rpg_bg 60
execute if score #q1_usurper rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_usurper rpg_bg = #qwait_ov rpg_bg
