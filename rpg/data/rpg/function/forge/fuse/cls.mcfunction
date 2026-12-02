# 主手是哪一类（as 玩家）
data modify storage rpg:forge fu merge value {cls:"",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/sword[minecraft:custom_data~{rpg_eq:{}},!minecraft:custom_data~{rpg_class:"dagger"}] run data modify storage rpg:forge fu merge value {cls:"sword",cf:",!minecraft:custom_data~{rpg_class:\"dagger\"}"}
execute if items entity @s weapon.mainhand #rpg:fuse/dagger[minecraft:custom_data~{rpg_eq:{}},minecraft:custom_data~{rpg_class:"dagger"}] run data modify storage rpg:forge fu merge value {cls:"dagger",cf:",minecraft:custom_data~{rpg_class:\"dagger\"}"}
execute if items entity @s weapon.mainhand #rpg:fuse/axe[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"axe",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/mace[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"mace",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/spear[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"spear",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/bow[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"bow",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/crossbow[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"crossbow",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/head[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"head",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/chest[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"chest",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/legs[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"legs",cf:""}
execute if items entity @s weapon.mainhand #rpg:fuse/feet[minecraft:custom_data~{rpg_eq:{}}] run data modify storage rpg:forge fu merge value {cls:"feet",cf:""}
