particle minecraft:dust_color_transition{from_color:[0.9,0.64,0.24],to_color:[0.72,0.58,0.04],scale:1.6} ~ ~0.4 ~ 4 0.2 4 0 16
particle minecraft:wax_on ~ ~1 ~ 3 1 3 0.01 6
execute if score #ph rpg_bg_life matches 2.. run playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 0.6 0.6
