# 步 6：每位领主被亲手驱魔一次（任意裁决）掉一枚该柱七罪余烬
loot give @s loot rpg:bossgen/ember/beelzebub
# 步 7：七罪领主接入原质首杀（阅历 +40，不给技能点）
function rpg:sephira/boss/cr_lord4
# 步 6：王座首胜额外一份专属锻造材料
execute if score #vd_throne rpg_bg matches 1 unless entity @s[tag=rpg.bg.thw.4] run function rpg:bossgen/throne/first_win_4
# 步 4：七柱结案记账
execute if entity @s[tag=rpg.bg.ex.4] run return 0
tag @s add rpg.bg.ex.4
scoreboard players add @s rpg_bg_exm 8
scoreboard players add @s rpg_bg_exc 1
execute if score @s rpg_bg_exc matches 7 unless entity @s[tag=rpg.bg.case7] run function rpg:bossgen/verdict/grant_case7
