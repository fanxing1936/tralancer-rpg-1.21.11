$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:1}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k1
# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_model_data".strings set value ["arts_c$(c)k1"]
# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力
execute if score @s rpg_art_cls matches 1..4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
execute if score @s rpg_art_cls matches 5 unless items entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents #minecraft:spears run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.id set value "minecraft:stick"
execute if score @s rpg_art_cls matches 6 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:bow"
execute if score @s rpg_art_cls matches 7 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:crossbow"
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:max_stack_size" set value 1
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
item replace entity @s hotbar.0 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:2}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k2
# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_model_data".strings set value ["arts_c$(c)k2"]
# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力
execute if score @s rpg_art_cls matches 1..4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
execute if score @s rpg_art_cls matches 5 unless items entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents #minecraft:spears run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.id set value "minecraft:stick"
execute if score @s rpg_art_cls matches 6 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:bow"
execute if score @s rpg_art_cls matches 7 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:crossbow"
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:max_stack_size" set value 1
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
item replace entity @s hotbar.1 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:3}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k3
# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_model_data".strings set value ["arts_c$(c)k3"]
# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力
execute if score @s rpg_art_cls matches 1..4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
execute if score @s rpg_art_cls matches 5 unless items entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents #minecraft:spears run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.id set value "minecraft:stick"
execute if score @s rpg_art_cls matches 6 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:bow"
execute if score @s rpg_art_cls matches 7 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:crossbow"
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:max_stack_size" set value 1
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
item replace entity @s hotbar.2 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:4}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k4
# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_model_data".strings set value ["arts_c$(c)k4"]
# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力
execute if score @s rpg_art_cls matches 1..4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
execute if score @s rpg_art_cls matches 5 unless items entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents #minecraft:spears run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.id set value "minecraft:stick"
execute if score @s rpg_art_cls matches 6 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:bow"
execute if score @s rpg_art_cls matches 7 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:crossbow"
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:max_stack_size" set value 1
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
item replace entity @s hotbar.3 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:5}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k5
# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_model_data".strings set value ["arts_c$(c)k5"]
# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力
execute if score @s rpg_art_cls matches 1..4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
execute if score @s rpg_art_cls matches 5 unless items entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents #minecraft:spears run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.id set value "minecraft:stick"
execute if score @s rpg_art_cls matches 6 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:bow"
execute if score @s rpg_art_cls matches 7 unless data entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:item_model" set value "minecraft:crossbow"
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:max_stack_size" set value 1
execute if score @s rpg_art_cls matches 6..7 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:consumable" set value {consume_seconds:100000f,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:0b}
item replace entity @s hotbar.4 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:9}
item replace entity @s hotbar.8 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
execute if items entity @s hotbar.5 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.5 with minecraft:air
execute if items entity @s hotbar.6 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.6 with minecraft:air
execute if items entity @s hotbar.7 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.7 with minecraft:air
$execute if score @s rpg_art_cl2 matches 1.. run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).off
$execute if score @s rpg_art_cl2 matches 1.. run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:0,o:1b}
execute if score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
execute unless score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand with minecraft:air
