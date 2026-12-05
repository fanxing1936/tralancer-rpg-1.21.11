# 无底坑（rpg:abyss / rpg:abyss_pit）坑心：站在坑底正中的坐标。由 add_overworld.py 按 overworld_world.ABYSS 生成，别手改
data modify storage rpg:abyss center set value {x:2440,y:-40,z:1710,floor_r:60,rim_r:112,biome_r:220}
scoreboard objectives add rpg_abyss dummy
scoreboard players set #cx rpg_abyss 2440
scoreboard players set #cy rpg_abyss -40
scoreboard players set #cz rpg_abyss 1710
scoreboard players set #floor_r rpg_abyss 60
