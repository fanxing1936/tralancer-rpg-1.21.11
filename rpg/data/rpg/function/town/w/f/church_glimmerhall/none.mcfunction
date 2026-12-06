# 占地连同外面一圈都加载着才做（否则下次再试）
execute unless block ~-5 -64 ~-5 minecraft:structure_void unless block ~-5 -64 ~77 minecraft:structure_void unless block ~51 -64 ~-5 minecraft:structure_void unless block ~51 -64 ~77 minecraft:structure_void run function rpg:town/w/f/church_glimmerhall/none_do
