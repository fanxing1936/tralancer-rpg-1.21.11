# 当前该做的一件事（as 玩家）→ storage rpg:guide nx（文字）与 #k rpg_gd（节点序号，0 = 没有）
data modify storage rpg:guide nx set value ""
scoreboard players set #k rpg_gd 0
execute if score @s rpg_pa_wt = @s rpg_sef run return run data modify storage rpg:guide nx set value "综合能力够了：先走完一条连着这一阶的路径。"
execute unless entity @s[advancements={rpg:guide/onboard=true}] unless entity @s[scores={rpg_ob=100}] run return run function rpg:guide/next/n1
execute unless entity @s[advancements={rpg:guide/smelt=true}] unless entity @s[scores={rpg_gear=1..}] run return run function rpg:guide/next/n3
execute unless entity @s[advancements={rpg:guide/refine=true}] run return run function rpg:guide/next/n4
execute unless entity @s[advancements={rpg:guide/tier1=true}] unless entity @s[scores={rpg_sef=1..}] run return run function rpg:guide/next/n5
execute unless entity @s[advancements={rpg:guide/home=true}] unless entity @s[scores={rpg_tl_gift=1..}] run return run function rpg:guide/next/n6
execute unless entity @s[advancements={rpg:guide/bench=true}] run return run function rpg:guide/next/n7
execute unless entity @s[advancements={rpg:guide/trade=true}] run return run function rpg:guide/next/n8
execute unless entity @s[advancements={rpg:guide/bounty=true}] unless entity @s[scores={rpg_bt_total=1..}] run return run function rpg:guide/next/n9
execute unless entity @s[advancements={rpg:guide/pillar=true}] unless entity @s[scores={rpg_pillar=1..3}] run return run function rpg:guide/next/n10
execute unless entity @s[advancements={rpg:guide/biomes=true}] run return run function rpg:guide/next/n11
execute unless entity @s[advancements={rpg:guide/elite=true}] unless entity @s[scores={rpg_el_kill=1..}] run return run function rpg:guide/next/n12
execute unless entity @s[advancements={rpg:guide/event=true}] run return run function rpg:guide/next/n13
execute unless entity @s[advancements={rpg:guide/blueprint=true}] run return run function rpg:guide/next/n14
execute unless entity @s[advancements={rpg:guide/paradise=true}] unless entity @s[scores={rpg_pl_best=0..}] run return run function rpg:guide/next/n15
execute unless entity @s[advancements={rpg:guide/arts=true}] run return run function rpg:guide/next/n16
execute unless entity @s[advancements={rpg:guide/force=true}] unless entity @s[scores={rpg_force=1..}] run return run function rpg:guide/next/n17
execute unless entity @s[advancements={rpg:guide/truename=true}] run return run function rpg:guide/next/n18
execute unless entity @s[advancements={rpg:guide/verdict=true}] unless entity @s[scores={rpg_ex_rites=1..}] run return run function rpg:guide/next/n19
execute unless entity @s[advancements={rpg:guide/pact=true}] unless entity @s[scores={rpg_pact=1..}] run return run function rpg:guide/next/n20
execute unless entity @s[advancements={rpg:guide/taint=true}] run return run function rpg:guide/next/n21
execute unless entity @s[advancements={rpg:guide/daath=true}] unless entity @s[scores={rpg_daath=1}] run return run function rpg:guide/next/n22
execute unless entity @s[advancements={rpg:guide/boss_human=true}] unless score @s rpg_bk_saul matches 1.. unless score @s rpg_bk_jacques matches 1.. unless score @s rpg_bk_pope matches 1.. unless score @s rpg_bk_usurper matches 1.. run return run function rpg:guide/next/n23
execute unless entity @s[advancements={rpg:guide/boss_heaven=true}] unless score @s rpg_bk_michael matches 1.. unless score @s rpg_bk_lucifer matches 1.. run return run function rpg:guide/next/n24
execute unless entity @s[advancements={rpg:guide/crown=true}] unless entity @s[scores={rpg_sef=10..}] run return run function rpg:guide/next/n25
