scoreboard players set #apple_t rpg_lub 1200
execute store result score #as rpg_lub run random value 1..6
execute if score #as rpg_lub matches 1 positioned ~20 ~ ~0 run function rpg:lucifer_boss/p3/apple/spawn_at
execute if score #as rpg_lub matches 2 positioned ~-20 ~ ~0 run function rpg:lucifer_boss/p3/apple/spawn_at
execute if score #as rpg_lub matches 3 positioned ~0 ~ ~20 run function rpg:lucifer_boss/p3/apple/spawn_at
execute if score #as rpg_lub matches 4 positioned ~0 ~ ~-20 run function rpg:lucifer_boss/p3/apple/spawn_at
execute if score #as rpg_lub matches 5 positioned ~15 ~ ~15 run function rpg:lucifer_boss/p3/apple/spawn_at
execute if score #as rpg_lub matches 6 positioned ~-15 ~ ~-15 run function rpg:lucifer_boss/p3/apple/spawn_at
