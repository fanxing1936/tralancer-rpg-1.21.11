# 过场 D 开始
scoreboard players set #cut rpg_lufinal 4
data modify storage rpg:lufinal cutid set value "D"
function rpg:lufinal/cut/begin
execute if score #seenD rpg_lufinal matches 1 run function rpg:lufinal/cut/skip_offer
scoreboard players set #seenD rpg_lufinal 1
