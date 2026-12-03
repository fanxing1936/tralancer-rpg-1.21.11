particle minecraft:dust_color_transition{from_color:[0.65,0.69,0.79],to_color:[0.42,0.42,0.44],scale:1.6} ~ ~0.4 ~ 4 0.2 4 0 16
particle minecraft:sculk_soul ~ ~1 ~ 3 1 3 0.01 6
execute if score #ph rpg_bg_life matches 2.. run playsound minecraft:entity.warden.heartbeat hostile @s ~ ~ ~ 0.6 0.6
