$data remove storage rpg:arts p$(id)
$data modify storage rpg:arts p$(id).main set from entity @s SelectedItem
$data modify storage rpg:arts p$(id).inv set from entity @s Inventory
$data remove storage rpg:arts p$(id).inv[{Slot:$(sel)b}]
$execute if score #o rpg_art matches 1.. run data modify storage rpg:arts p$(id).off set from entity @s equipment.offhand
$execute if score #o rpg_art matches 0 if items entity @s weapon.offhand * run data modify storage rpg:arts p$(id).offx set from entity @s equipment.offhand
