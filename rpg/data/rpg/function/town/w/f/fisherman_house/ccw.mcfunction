# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-76 minecraft:structure_void unless block ~-5 -64 ~5 minecraft:structure_void unless block ~75 -64 ~-76 minecraft:structure_void unless block ~75 -64 ~5 minecraft:structure_void run function rpg:town/w/f/fisherman_house/ccw_do
