execute store result storage rpg:bossgen_fx m.yaw int 1 run random value 0..359
scoreboard players set #d rpg_bg_life 24
execute if score #ph rpg_bg_life matches 1 run scoreboard players set #d rpg_bg_life 16
execute if score #ph rpg_bg_life matches 2 run scoreboard players set #d rpg_bg_life 10
execute if score #ph rpg_bg_life matches 3.. run scoreboard players set #d rpg_bg_life 6
execute store result storage rpg:bossgen_fx m.d int 1 run scoreboard players get #d rpg_bg_life
function rpg:bossgen_fx/saul/whoosh with storage rpg:bossgen_fx m
particle minecraft:dust_color_transition{from_color:[0.9,0.87,0.81],to_color:[0.47,0.47,0.47],scale:2.2} ~ ~0.3 ~ 6 0.2 6 0 12
