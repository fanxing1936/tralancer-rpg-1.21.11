execute if score #t20 rpg_art matches 0 run function rpg:arts/purge
execute if entity @s[tag=rpg.art.on] run return run function rpg:arts/on/tick
scoreboard players set @s rpg_art_dead 0
scoreboard players set @s rpg_art_left 0
function rpg:arts/off/tick
