particle minecraft:dust_color_transition{from_color:[0.37,0.84,0.55],to_color:[0.0,0.29,0.11],scale:1.6} ~ ~0.4 ~ 4 0.2 4 0 16
particle minecraft:end_rod ~ ~1 ~ 3 1 3 0.01 6
execute if score #ph rpg_bg_life matches 2.. run playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 0.6 0.6
