# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-5 minecraft:structure_void unless block ~-5 -64 ~127 minecraft:structure_void unless block ~145 -64 ~-5 minecraft:structure_void unless block ~145 -64 ~127 minecraft:structure_void run function rpg:town/w/f/lone_fort/none_do
