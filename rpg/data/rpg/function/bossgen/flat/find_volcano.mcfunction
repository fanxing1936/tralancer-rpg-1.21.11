function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 1 run return 0
execute positioned ~36 ~ ~ if loaded ~ ~ ~ positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_wet run return run function rpg:bossgen/flat/place_fallback
execute positioned ~-36 ~ ~ if loaded ~ ~ ~ positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_wet run return run function rpg:bossgen/flat/place_fallback
execute positioned ~ ~ ~36 if loaded ~ ~ ~ positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_wet run return run function rpg:bossgen/flat/place_fallback
execute if loaded ~ ~ ~ run function rpg:bossgen/flat/place_fallback
