# 一个探测点（宏 x z x1=x+128 z1=z+128）：三点测距估出最近那座镇，已经记下的就跳过
$execute positioned $(x) 0 $(z) store success score #ok rpg_tw store result score #d0 rpg_tw run locate structure #rpg:towns
execute if score #ok rpg_tw matches 0 run return 0
$execute positioned $(x1) 0 $(z) store result score #d1 rpg_tw run locate structure #rpg:towns
$execute positioned $(x) 0 $(z1) store result score #d2 rpg_tw run locate structure #rpg:towns
$scoreboard players set #px rpg_tw $(x)
$scoreboard players set #pz rpg_tw $(z)
function rpg:town/w/sv/solve
function rpg:town/w/sv/near
execute if score #dup rpg_tw matches 1 run return 0
scoreboard players set #it rpg_tw 0
function rpg:town/w/sv/ref
