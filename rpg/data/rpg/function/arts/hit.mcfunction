execute store result storage rpg:arts h.d float 0.1 run scoreboard players get #d rpg_art
execute if entity @a[tag=rpg.art.me,limit=1] run return run function rpg:arts/hit_by with storage rpg:arts h
function rpg:arts/hit_no with storage rpg:arts h
