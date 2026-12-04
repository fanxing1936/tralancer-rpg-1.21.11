execute if score #cath_built rpg_bg matches 1 run return 0
execute unless score #cath_pending rpg_bg matches 1 run return 0
execute store result storage rpg:bossgen cath.x int 1 run scoreboard players get #cath_tx rpg_bg
execute store result storage rpg:bossgen cath.z int 1 run scoreboard players get #cath_tz rpg_bg
function rpg:bossgen/cathedral/place_macro with storage rpg:bossgen cath
