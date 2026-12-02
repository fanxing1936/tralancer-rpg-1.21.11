# 每个特效实体每刻（as/at 它）。
scoreboard players remove @s rpg_art_fl 1
execute if score @s rpg_art_fl matches ..0 run return run kill @s
execute if score @s rpg_art_fk matches 1.. run function rpg:arts/fx/kind
