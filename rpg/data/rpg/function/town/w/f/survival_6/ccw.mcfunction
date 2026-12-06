# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-28 minecraft:structure_void unless block ~-5 -64 ~5 minecraft:structure_void unless block ~29 -64 ~-28 minecraft:structure_void unless block ~29 -64 ~5 minecraft:structure_void run function rpg:town/w/f/survival_6/ccw_do
