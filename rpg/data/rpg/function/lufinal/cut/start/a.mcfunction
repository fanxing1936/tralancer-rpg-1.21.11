# 过场 A 开始
scoreboard players set #cut rpg_lufinal 1
data modify storage rpg:lufinal cutid set value "A"
function rpg:lufinal/cut/begin
execute if score #seenA rpg_lufinal matches 1 run function rpg:lufinal/cut/skip_offer
scoreboard players set #seenA rpg_lufinal 1
