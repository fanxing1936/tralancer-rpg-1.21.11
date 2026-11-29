scoreboard players set #n rpg_tw 300
$execute in minecraft:overworld positioned $(x) 0 $(z) run function rpg:town/q/path
execute unless data storage rpg:town q.p[0] run scoreboard players set #qs rpg_tw 4
