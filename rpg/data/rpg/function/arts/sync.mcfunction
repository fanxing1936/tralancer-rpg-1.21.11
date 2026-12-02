execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{}}] run return 0
execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id
function rpg:arts/sync_m with storage rpg:arts tmp
