scoreboard players set #st_jacques rpg_bg 0
scoreboard players set #nat_jacques rpg_bg 0
scoreboard players set #h_jacques rpg_bg 0
execute if score #q1_jacques rpg_bg matches 1.. run scoreboard players set #qw_jacques rpg_bg 60
execute if score #q1_jacques rpg_bg matches 1.. if score #qwait_ov rpg_bg matches 1.. run scoreboard players operation #qw_jacques rpg_bg = #qwait_ov rpg_bg
function rpg:bossgen/jacques/clear_escort
