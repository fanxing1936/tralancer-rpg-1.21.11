scoreboard players add #s4_rot rpg_lub 1
execute if score #s4_rot rpg_lub matches 5.. run scoreboard players set #s4_rot rpg_lub 0
execute if score #s4_rot rpg_lub matches 0 run return run function rpg:lucifer_boss/p4/charge/start
execute if score #s4_rot rpg_lub matches 1 run return run function rpg:lucifer_boss/p4/spew/start
execute if score #s4_rot rpg_lub matches 2 run return run function rpg:lucifer_boss/p4/scatter/start
execute if score #s4_rot rpg_lub matches 3 run return run function rpg:lucifer_boss/p4/feast/start
function rpg:lucifer_boss/p4/pool/start
