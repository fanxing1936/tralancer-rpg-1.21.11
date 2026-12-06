$execute positioned $(x) 0 $(z) store success score #ok rpg_tw store result score #d0 rpg_tw run locate structure #rpg:towns
execute if score #ok rpg_tw matches 1 if score #d0 rpg_tw matches 0 run return run function rpg:town/w/sv/add
$execute positioned $(x1) 0 $(z) store result score #d1 rpg_tw run locate structure #rpg:towns
$execute positioned $(x) 0 $(z1) store result score #d2 rpg_tw run locate structure #rpg:towns
$scoreboard players set #px rpg_tw $(x)
$scoreboard players set #pz rpg_tw $(z)
function rpg:town/w/sv/solve
scoreboard players add #it rpg_tw 1
execute if score #it rpg_tw matches ..3 run function rpg:town/w/sv/ref
