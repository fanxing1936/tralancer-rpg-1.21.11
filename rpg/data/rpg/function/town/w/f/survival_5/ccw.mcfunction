# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-27 minecraft:structure_void unless block ~-5 -64 ~5 minecraft:structure_void unless block ~37 -64 ~-27 minecraft:structure_void unless block ~37 -64 ~5 minecraft:structure_void run function rpg:town/w/f/survival_5/ccw_do
