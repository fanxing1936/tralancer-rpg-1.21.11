function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 1 run return 0
execute if loaded ~ ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
execute if entity @e[type=minecraft:marker,tag=rpg.bg.drop.new] run scoreboard players set #fok rpg_bg 1
