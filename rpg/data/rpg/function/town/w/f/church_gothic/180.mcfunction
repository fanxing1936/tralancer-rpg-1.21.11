# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-40 -64 ~-34 minecraft:structure_void unless block ~-40 -64 ~5 minecraft:structure_void unless block ~5 -64 ~-34 minecraft:structure_void unless block ~5 -64 ~5 minecraft:structure_void run function rpg:town/w/f/church_gothic/180_do
