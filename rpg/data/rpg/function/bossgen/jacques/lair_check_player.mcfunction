scoreboard players set #jok rpg_bg 0
execute if score @s rpg_heresy matches 10.. run scoreboard players set #jok rpg_bg 1
execute if items entity @s container.* minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] run scoreboard players set #jok rpg_bg 1
execute if items entity @s weapon.offhand minecraft:paper[minecraft:custom_data~{rpg_bg_summons:1b}] run scoreboard players set #jok rpg_bg 1
execute if score #jok rpg_bg matches 0 run return 0
summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
scoreboard players set #req_via rpg_bg 3
scoreboard players set #req_lair rpg_bg 1
scoreboard players set #req_item rpg_bg 0
scoreboard players set #req_at_mark rpg_bg 1
function rpg:bossgen/b/jacques/request
execute unless score #req_ok rpg_bg matches 1 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
