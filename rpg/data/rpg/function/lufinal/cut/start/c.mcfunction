# 过场 C 开始
scoreboard players set #cut rpg_lufinal 3
data modify storage rpg:lufinal cutid set value "C"
function rpg:lufinal/cut/begin
execute if score #seenC rpg_lufinal matches 1 run function rpg:lufinal/cut/skip_offer
scoreboard players set #seenC rpg_lufinal 1
