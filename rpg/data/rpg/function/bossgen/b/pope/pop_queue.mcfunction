scoreboard players operation #pop_id rpg_bg = #q1_pope rpg_bg
scoreboard players operation #req_via rpg_bg = #qv1_pope rpg_bg
scoreboard players operation #req_lair rpg_bg = #ql1_pope rpg_bg
scoreboard players operation #req_item rpg_bg = #qi1_pope rpg_bg
scoreboard players operation #q1_pope rpg_bg = #q2_pope rpg_bg
scoreboard players operation #qv1_pope rpg_bg = #qv2_pope rpg_bg
scoreboard players operation #ql1_pope rpg_bg = #ql2_pope rpg_bg
scoreboard players operation #qi1_pope rpg_bg = #qi2_pope rpg_bg
scoreboard players operation #q2_pope rpg_bg = #q3_pope rpg_bg
scoreboard players operation #qv2_pope rpg_bg = #qv3_pope rpg_bg
scoreboard players operation #ql2_pope rpg_bg = #ql3_pope rpg_bg
scoreboard players operation #qi2_pope rpg_bg = #qi3_pope rpg_bg
scoreboard players set #q3_pope rpg_bg 0
execute as @a if score @s rpg_bg_id = #pop_id rpg_bg at @s run function rpg:bossgen/b/pope/request
