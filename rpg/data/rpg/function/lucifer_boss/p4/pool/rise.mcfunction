data merge entity @s {Invulnerable:0b}
function rpg:lufinal/fx/pool/rise
# 虚空拉扯全场最多两次，且交替于激光风车
execute if score #pull_n rpg_lub matches ..1 if score #pool_alt rpg_lub matches 0 run return run function rpg:lucifer_boss/p4/pool/go_pull
scoreboard players set #pool_alt rpg_lub 0
function rpg:lucifer_boss/p4/pinwheel/start
