$execute store result score #n rpg_art run clear @s *[minecraft:custom_data~{rpg_art:{}},!minecraft:custom_data~{rpg_art:{sid:$(sid)}}]
execute if score #n rpg_art matches 1.. run function rpg:arts/mirror/all
