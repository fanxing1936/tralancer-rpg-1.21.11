# 若祭坛上仍有余烬且未过期：直接续打，不消耗祭品
execute if score #em_hp7 rpg_bg matches 1.. if score #now rpg_bg <= #em_exp7 rpg_bg run return run function rpg:bossgen/throne/resume_7
execute if score #th_lit7 rpg_bg matches 1.. run return 0
execute if score #th_cd7 rpg_bg > #now rpg_bg run return run tellraw @s ["",{"text":"〖玛门〗","color":"#E6A23C","bold":true,"italic":false},{"text":"  这座王座仍在冷却中（全服冷却 1 个游戏日）。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players add @s rpg_bg_cd_l7 0
execute if score @s rpg_bg_cd_l7 > #now rpg_bg run return run tellraw @s ["",{"text":"〖玛门〗","color":"#E6A23C","bold":true,"italic":false},{"text":"  你与玛门王座的个人冷却尚未结束。","color":"#9C9A94","bold":false,"italic":false}]
# 消耗 1 份祭品（1 罪仆遗骸 / 2 未立约契约书）
execute if score #offer_kind rpg_bg matches 1 run clear @s minecraft:bone[minecraft:custom_data~{rpg_bg_remains:7}] 1
execute if score #offer_kind rpg_bg matches 2 run clear @s minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:7},!minecraft:custom_data~{pact_signed:1b}] 1
scoreboard players set #th_lit7 rpg_bg 1
scoreboard players operation #th_h7 rpg_bg = @s rpg_bg_id
scoreboard players operation #th_cd7 rpg_bg = #now rpg_bg
scoreboard players add #th_cd7 rpg_bg 24000
scoreboard players operation @s rpg_bg_cd_l7 = #now rpg_bg
scoreboard players add @s rpg_bg_cd_l7 24000
tellraw @a[distance=..64] ["",{"text":"〖玛门〗","color":"#E6A23C","bold":true,"italic":false},{"text":"  祭品已被王座吞噬，七根残柱正逐根点燃……","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"lord7",via:"ritual",t:0,n:7}
function #rpg:bossgen_fx/item_use
