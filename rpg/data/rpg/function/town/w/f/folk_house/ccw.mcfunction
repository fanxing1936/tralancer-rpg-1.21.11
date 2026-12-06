# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-60 minecraft:structure_void unless block ~-5 -64 ~5 minecraft:structure_void unless block ~35 -64 ~-60 minecraft:structure_void unless block ~35 -64 ~5 minecraft:structure_void run function rpg:town/w/f/folk_house/ccw_do
