# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-40 minecraft:structure_void unless block ~-5 -64 ~5 minecraft:structure_void unless block ~59 -64 ~-40 minecraft:structure_void unless block ~59 -64 ~5 minecraft:structure_void run function rpg:town/w/f/roadside_tavern/ccw_do
