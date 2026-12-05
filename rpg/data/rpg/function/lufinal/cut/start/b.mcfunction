# 过场 B 开始
scoreboard players set #cut rpg_lufinal 2
data modify storage rpg:lufinal cutid set value "B"
function rpg:lufinal/cut/begin
execute if score #seenB rpg_lufinal matches 1 run function rpg:lufinal/cut/skip_offer
scoreboard players set #seenB rpg_lufinal 1
