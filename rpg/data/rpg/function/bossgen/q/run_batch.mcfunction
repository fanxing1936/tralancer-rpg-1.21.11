$execute in minecraft:overworld positioned $(x) $(y) $(z) run function rpg:bossgen/q/dispatch
scoreboard players add #bq_i rpg_bg 1
execute if score #bq_i rpg_bg >= #bq_n rpg_bg run scoreboard players set #bq_st rpg_bg 0
