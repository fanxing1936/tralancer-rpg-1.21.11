execute unless predicate rpg:town_models/town_hollow_big/invisible run effect give @s minecraft:invisibility infinite 0 true
# 性能（2026-11-29）：48 格内没有玩家就不转身、不播动画（没人看得见；城镇里几十个模型每刻都在动）
execute unless entity @a[distance=..48] run return 0
execute on passengers if entity @s[type=minecraft:item_display,tag=rpg.tw.model.hollow_big.part] run rotate @s ~ 0
function rpg:town_models/town_hollow_big/anim/tick
execute unless score @s rpg_tw_m11_anim matches 2 run function rpg:town_models/town_hollow_big/attack_probe
