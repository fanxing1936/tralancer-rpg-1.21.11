# 同步已有计分可判定的旅途节点 + 状态类情境提示（as 玩家）
execute if entity @s[advancements={rpg:guide/onboard=false},scores={rpg_ob=100}] run function rpg:guide/done/onboard
execute if entity @s[advancements={rpg:guide/prologue=false},scores={rpg_pr_done=1..}] run function rpg:guide/done/prologue
execute if entity @s[advancements={rpg:guide/smelt=false},scores={rpg_gear=1..}] run function rpg:guide/done/smelt
execute if entity @s[advancements={rpg:guide/tier1=false},scores={rpg_sef=1..}] run function rpg:guide/done/tier1
execute if entity @s[advancements={rpg:guide/home=false},scores={rpg_tl_gift=1..}] run function rpg:guide/done/home
execute if entity @s[advancements={rpg:guide/bounty=false},scores={rpg_bt_total=1..}] run function rpg:guide/done/bounty
execute if entity @s[advancements={rpg:guide/pillar=false},scores={rpg_pillar=1..3}] run function rpg:guide/done/pillar
execute if entity @s[advancements={rpg:guide/elite=false},scores={rpg_el_kill=1..}] run function rpg:guide/done/elite
execute if entity @s[advancements={rpg:guide/paradise=false},scores={rpg_pl_best=0..}] run function rpg:guide/done/paradise
execute if entity @s[advancements={rpg:guide/force=false},scores={rpg_force=1..}] run function rpg:guide/done/force
execute if entity @s[advancements={rpg:guide/verdict=false},scores={rpg_ex_rites=1..}] run function rpg:guide/done/verdict
execute if entity @s[advancements={rpg:guide/pact=false},scores={rpg_pact=1..}] run function rpg:guide/done/pact
execute if entity @s[advancements={rpg:guide/daath=false},scores={rpg_daath=1}] run function rpg:guide/done/daath
execute if entity @s[advancements={rpg:guide/crown=false},scores={rpg_sef=10..}] run function rpg:guide/done/crown
execute if entity @s[advancements={rpg:guide/biomes=false},scores={rpg_xb_n=5..}] run function rpg:guide/done/biomes
execute if entity @s[advancements={rpg:guide/bench=false},scores={rpg_pa_fg=1..}] run function rpg:guide/done/bench
execute if entity @s[advancements={rpg:guide/bench=false},scores={rpg_alc_made=1..}] run function rpg:guide/done/bench
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.1] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.2] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.3] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.4] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.5] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.6] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/truename=false},tag=rpg.name.7] run function rpg:guide/done/truename
execute if entity @s[advancements={rpg:guide/boss_human=false}] if score @s rpg_bk_saul matches 1.. run function rpg:guide/done/boss_human
execute if entity @s[advancements={rpg:guide/boss_human=false}] if score @s rpg_bk_jacques matches 1.. run function rpg:guide/done/boss_human
execute if entity @s[advancements={rpg:guide/boss_human=false}] if score @s rpg_bk_pope matches 1.. run function rpg:guide/done/boss_human
execute if entity @s[advancements={rpg:guide/boss_human=false}] if score @s rpg_bk_usurper matches 1.. run function rpg:guide/done/boss_human
execute if entity @s[advancements={rpg:guide/boss_heaven=false}] if score @s rpg_bk_michael matches 1.. run function rpg:guide/done/boss_heaven
execute if entity @s[advancements={rpg:guide/boss_heaven=false}] if score @s rpg_bk_lucifer matches 1.. run function rpg:guide/done/boss_heaven
execute unless score @s rpg_ob matches 100 run return 0
execute if entity @s[tag=!rpg.gd.t.tier2,scores={rpg_sef=2..}] run function rpg:guide/tip/tier2
execute if entity @s[tag=!rpg.gd.t.tier5,scores={rpg_sef=5..}] run function rpg:guide/tip/tier5
execute if entity @s[tag=!rpg.gd.t.tier7,scores={rpg_sef=7..}] run function rpg:guide/tip/tier7
execute if entity @s[tag=!rpg.gd.t.taint30,scores={rpg_taint=30..}] run function rpg:guide/tip/taint30
execute if entity @s[tag=!rpg.gd.t.taint60,scores={rpg_taint=60..}] run function rpg:guide/tip/taint60
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:swords[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:axes[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand #minecraft:spears[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:mace[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:bow[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.weapon] if items entity @s weapon.mainhand minecraft:crossbow[minecraft:custom_data~{rpg_eq:{}}] run function rpg:guide/tip/weapon
execute if entity @s[tag=!rpg.gd.t.stone,tag=rpg.fg.sm] run function rpg:guide/tip/stone
execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.holy] run function rpg:guide/tip/relic
execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.h.devil_tag1] run function rpg:guide/tip/relic
execute if entity @s[tag=!rpg.gd.t.relic,tag=rpg.h.devil_weapon_tag1] run function rpg:guide/tip/relic
