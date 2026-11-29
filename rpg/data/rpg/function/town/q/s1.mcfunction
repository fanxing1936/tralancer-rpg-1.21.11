scoreboard players set #n rpg_tw 400
scoreboard players set #nv rpg_tw 40
$execute in minecraft:overworld positioned $(x) $(h) $(z) run function rpg:town/q/pad
execute unless data storage rpg:town q.f[0] run scoreboard players set #bn rpg_tw 0
execute unless data storage rpg:town q.f[0] run scoreboard players set #qs rpg_tw 2
