scoreboard players set #sweep_t rpg_bg 0
execute unless score #fight rpg_sl matches 1 as @e[tag=rpg.bg.m.saul,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute if score #fight rpg_sl matches 1 as @e[tag=rpg.bg.m.saul,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_saul rpg_bg run function rpg:bossgen/sweep_ent
execute unless score #fight rpg_jq matches 1 as @e[tag=rpg.bg.m.jacques,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute if score #fight rpg_jq matches 1 as @e[tag=rpg.bg.m.jacques,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_jacques rpg_bg run function rpg:bossgen/sweep_ent
execute unless score #stage rpg_pf matches 1.. as @e[tag=rpg.bg.m.pope,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute if score #stage rpg_pf matches 1.. as @e[tag=rpg.bg.m.pope,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_pope rpg_bg run function rpg:bossgen/sweep_ent
execute unless score #fight rpg_ub matches 1 as @e[tag=rpg.bg.m.usurper,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute if score #fight rpg_ub matches 1 as @e[tag=rpg.bg.m.usurper,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_usurper rpg_bg run function rpg:bossgen/sweep_ent
execute unless score #pro rpg_mk matches 1 unless score #fight rpg_mk matches 1 as @e[tag=rpg.bg.m.michael,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute unless score #pro rpg_mk matches 1 if score #fight rpg_mk matches 1 as @e[tag=rpg.bg.m.michael,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_michael rpg_bg run function rpg:bossgen/sweep_ent
execute unless score #fight rpg_lub matches 1 as @e[tag=rpg.bg.m.lucifer,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] run function rpg:bossgen/sweep_ent
execute if score #fight rpg_lub matches 1 as @e[tag=rpg.bg.m.lucifer,tag=!rpg.slb.preview,tag=!rpg.jqb.preview,tag=!rpg.mk.preview] unless score @s rpg_bg_seq = #seq_lucifer rpg_bg run function rpg:bossgen/sweep_ent
