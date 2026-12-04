$execute in minecraft:overworld positioned $(x) $(y) $(z) run fill ~-$(r) ~-2 ~-$(r) ~$(r) ~-1 ~$(r) minecraft:stone_bricks replace #rpg:town_soft
scoreboard players remove #bq_y rpg_bg 2
scoreboard players add #bq_d rpg_bg 2
execute store result storage rpg:bossgen q.y int 1 run scoreboard players get #bq_y rpg_bg
execute if score #bq_d rpg_bg matches 32.. run scoreboard players set #bq_st rpg_bg 0
