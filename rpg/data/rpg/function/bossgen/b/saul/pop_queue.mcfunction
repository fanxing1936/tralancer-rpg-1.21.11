scoreboard players operation #pop_id rpg_bg = #q1_saul rpg_bg
scoreboard players operation #req_via rpg_bg = #qv1_saul rpg_bg
scoreboard players operation #req_lair rpg_bg = #ql1_saul rpg_bg
scoreboard players operation #req_item rpg_bg = #qi1_saul rpg_bg
scoreboard players operation #q1_saul rpg_bg = #q2_saul rpg_bg
scoreboard players operation #qv1_saul rpg_bg = #qv2_saul rpg_bg
scoreboard players operation #ql1_saul rpg_bg = #ql2_saul rpg_bg
scoreboard players operation #qi1_saul rpg_bg = #qi2_saul rpg_bg
scoreboard players operation #q2_saul rpg_bg = #q3_saul rpg_bg
scoreboard players operation #qv2_saul rpg_bg = #qv3_saul rpg_bg
scoreboard players operation #ql2_saul rpg_bg = #ql3_saul rpg_bg
scoreboard players operation #qi2_saul rpg_bg = #qi3_saul rpg_bg
scoreboard players set #q3_saul rpg_bg 0
execute as @a if score @s rpg_bg_id = #pop_id rpg_bg at @s run function rpg:bossgen/b/saul/request
