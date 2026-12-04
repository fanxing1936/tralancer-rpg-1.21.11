execute unless score #built rpg_tw matches 10 run return 0
execute if score #cath_built rpg_bg matches 1 run return 0
scoreboard players operation #cath_tx rpg_bg = #x10 rpg_tw
scoreboard players operation #cath_tz rpg_bg = #z10 rpg_tw
scoreboard players remove #cath_tx rpg_bg 160
scoreboard players remove #cath_tz rpg_bg 120
scoreboard players set #cath_pending rpg_bg 1
function rpg:bossgen/cathedral/try_pending
