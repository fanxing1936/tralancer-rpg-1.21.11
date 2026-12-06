# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-5 minecraft:structure_void unless block ~-5 -64 ~39 minecraft:structure_void unless block ~48 -64 ~-5 minecraft:structure_void unless block ~48 -64 ~39 minecraft:structure_void run function rpg:town/w/f/rustic_house/none_do
