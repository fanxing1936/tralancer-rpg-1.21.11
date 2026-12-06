# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-5 minecraft:structure_void unless block ~-5 -64 ~43 minecraft:structure_void unless block ~54 -64 ~-5 minecraft:structure_void unless block ~54 -64 ~43 minecraft:structure_void run function rpg:town/w/f/cozy_manor/none_do
