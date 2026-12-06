# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-5 minecraft:structure_void unless block ~-5 -64 ~69 minecraft:structure_void unless block ~133 -64 ~-5 minecraft:structure_void unless block ~133 -64 ~69 minecraft:structure_void run function rpg:town/w/f/castle_nicolae/none_do
