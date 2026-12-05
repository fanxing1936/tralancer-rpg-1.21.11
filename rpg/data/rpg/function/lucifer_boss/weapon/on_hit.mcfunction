advancement revoke @s only rpg:lucifer_boss/begin_end_hit
execute unless items entity @s weapon.mainhand minecraft:netherite_sword[minecraft:custom_data~{rpg_item:"begin_end"}] run return 0
execute store result score #now rpg_lub run time query gametime
tag @s add rpg.lub.be_att
# 扫描近距刚受击的敌对/首领目标（HurtTime=9..10）；跳过友军与玩家
execute at @s as @e[distance=..6.5,type=!minecraft:player,type=!minecraft:item,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,tag=!rpg.ally,nbt={HurtTime:10s},limit=1,sort=nearest] run function rpg:lucifer_boss/weapon/strike
tag @s remove rpg.lub.be_att
