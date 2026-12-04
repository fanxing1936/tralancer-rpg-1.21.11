# 首领调度初始化（add_bossgen.py）
scoreboard objectives add rpg_bg dummy
scoreboard objectives add rpg_bg_id dummy
scoreboard objectives add rpg_bg_u dummy
scoreboard objectives add rpg_bg_seq dummy
scoreboard objectives add rpg_bg_th dummy
scoreboard objectives add rpg_bg_unfin dummy
scoreboard objectives add rpg_bg_met dummy
scoreboard objectives add rpg_heresy dummy
scoreboard objectives add rpg_heresy_lv dummy
scoreboard objectives add rpg_bg_cd_hunt dummy
scoreboard objectives add rpg_bg_exm dummy
scoreboard objectives add rpg_bg_exc dummy
scoreboard objectives add rpg_bg_slm dummy
scoreboard objectives add rpg_bg_slc dummy
scoreboard objectives add rpg_bg_cd_saul dummy
scoreboard objectives add rpg_bg_nd_saul dummy
scoreboard objectives add rpg_bg_cd_jacques dummy
scoreboard objectives add rpg_bg_nd_jacques dummy
scoreboard objectives add rpg_bg_cd_pope dummy
scoreboard objectives add rpg_bg_nd_pope dummy
scoreboard objectives add rpg_bg_cd_usurper dummy
scoreboard objectives add rpg_bg_nd_usurper dummy
scoreboard objectives add rpg_bg_cd_michael dummy
scoreboard objectives add rpg_bg_nd_michael dummy
scoreboard objectives add rpg_bg_cd_lucifer dummy
scoreboard objectives add rpg_bg_nd_lucifer dummy
scoreboard objectives add rpg_bg_cd_l1 dummy
scoreboard objectives add rpg_bk_lord1 dummy
scoreboard objectives add rpg_bg_cd_l2 dummy
scoreboard objectives add rpg_bk_lord2 dummy
scoreboard objectives add rpg_bg_cd_l3 dummy
scoreboard objectives add rpg_bk_lord3 dummy
scoreboard objectives add rpg_bg_cd_l4 dummy
scoreboard objectives add rpg_bk_lord4 dummy
scoreboard objectives add rpg_bg_cd_l5 dummy
scoreboard objectives add rpg_bk_lord5 dummy
scoreboard objectives add rpg_bg_cd_l6 dummy
scoreboard objectives add rpg_bk_lord6 dummy
scoreboard objectives add rpg_bg_cd_l7 dummy
scoreboard objectives add rpg_bk_lord7 dummy
scoreboard players set #20 rpg_bg 20
scoreboard players set #24000 rpg_bg 24000
scoreboard players set #2 rpg_bg 2
scoreboard players set #3 rpg_bg 3
scoreboard players set #4 rpg_bg 4
scoreboard players set #35 rpg_bg 35
scoreboard players set #100 rpg_bg 100
execute unless score #next_id rpg_bg matches 1.. run scoreboard players set #next_id rpg_bg 1
execute unless score #seq rpg_bg matches 1.. run scoreboard players set #seq rpg_bg 1
execute unless score #omen_ov rpg_bg matches 0.. run scoreboard players set #omen_ov rpg_bg 0
execute unless score #retry_ov rpg_bg matches 0.. run scoreboard players set #retry_ov rpg_bg 0
execute unless score #qwait_ov rpg_bg matches 0.. run scoreboard players set #qwait_ov rpg_bg 0
execute unless score #ember_ttl rpg_bg matches 1.. run scoreboard players set #ember_ttl rpg_bg 24000
execute unless score #vacant rpg_bg matches 0.. run scoreboard players set #vacant rpg_bg 0
execute unless score #vacant_end rpg_bg matches 0.. run scoreboard players set #vacant_end rpg_bg 0
execute unless score #cath_built rpg_bg matches 0.. run scoreboard players set #cath_built rpg_bg 0
execute unless score #cath_pending rpg_bg matches 0.. run scoreboard players set #cath_pending rpg_bg 0
execute unless score #outpost_built rpg_bg matches 0.. run scoreboard players set #outpost_built rpg_bg 0
execute unless score #bq_st rpg_bg matches 0.. run scoreboard players set #bq_st rpg_bg 0
execute unless score #cd_tide_lord rpg_bg matches 0.. run scoreboard players set #cd_tide_lord rpg_bg 0
bossbar add rpg:bossgen_hunter ["",{"text":"追猎官","color":"#FFD85A","bold":true,"italic":false}]
bossbar set rpg:bossgen_hunter color yellow
bossbar set rpg:bossgen_hunter style notched_10
bossbar set rpg:bossgen_hunter max 480
bossbar set rpg:bossgen_hunter visible false
execute unless data storage rpg:bossgen fx run data modify storage rpg:bossgen fx set value {boss:"",via:"",t:0,n:0}
execute unless data storage rpg:bossgen q run data modify storage rpg:bossgen q set value {x:0,y:70,z:0,r:6,key:"",i:0}
execute unless score #st_saul rpg_bg matches 0.. run scoreboard players set #st_saul rpg_bg 0
execute unless score #cd_saul rpg_bg matches 0.. run scoreboard players set #cd_saul rpg_bg 0
execute unless score #nat_saul rpg_bg matches 0.. run scoreboard players set #nat_saul rpg_bg 0
execute unless score #q1_saul rpg_bg matches 0.. run scoreboard players set #q1_saul rpg_bg 0
execute unless score #q2_saul rpg_bg matches 0.. run scoreboard players set #q2_saul rpg_bg 0
execute unless score #q3_saul rpg_bg matches 0.. run scoreboard players set #q3_saul rpg_bg 0
execute unless score #qw_saul rpg_bg matches 0.. run scoreboard players set #qw_saul rpg_bg 0
execute unless score #seq_saul rpg_bg matches 0.. run scoreboard players set #seq_saul rpg_bg 0
execute unless score #fxn_saul rpg_bg matches 0.. run scoreboard players set #fxn_saul rpg_bg 0
execute unless score #st_jacques rpg_bg matches 0.. run scoreboard players set #st_jacques rpg_bg 0
execute unless score #cd_jacques rpg_bg matches 0.. run scoreboard players set #cd_jacques rpg_bg 0
execute unless score #nat_jacques rpg_bg matches 0.. run scoreboard players set #nat_jacques rpg_bg 0
execute unless score #q1_jacques rpg_bg matches 0.. run scoreboard players set #q1_jacques rpg_bg 0
execute unless score #q2_jacques rpg_bg matches 0.. run scoreboard players set #q2_jacques rpg_bg 0
execute unless score #q3_jacques rpg_bg matches 0.. run scoreboard players set #q3_jacques rpg_bg 0
execute unless score #qw_jacques rpg_bg matches 0.. run scoreboard players set #qw_jacques rpg_bg 0
execute unless score #seq_jacques rpg_bg matches 0.. run scoreboard players set #seq_jacques rpg_bg 0
execute unless score #fxn_jacques rpg_bg matches 0.. run scoreboard players set #fxn_jacques rpg_bg 0
execute unless score #st_pope rpg_bg matches 0.. run scoreboard players set #st_pope rpg_bg 0
execute unless score #cd_pope rpg_bg matches 0.. run scoreboard players set #cd_pope rpg_bg 0
execute unless score #nat_pope rpg_bg matches 0.. run scoreboard players set #nat_pope rpg_bg 0
execute unless score #q1_pope rpg_bg matches 0.. run scoreboard players set #q1_pope rpg_bg 0
execute unless score #q2_pope rpg_bg matches 0.. run scoreboard players set #q2_pope rpg_bg 0
execute unless score #q3_pope rpg_bg matches 0.. run scoreboard players set #q3_pope rpg_bg 0
execute unless score #qw_pope rpg_bg matches 0.. run scoreboard players set #qw_pope rpg_bg 0
execute unless score #seq_pope rpg_bg matches 0.. run scoreboard players set #seq_pope rpg_bg 0
execute unless score #fxn_pope rpg_bg matches 0.. run scoreboard players set #fxn_pope rpg_bg 0
execute unless score #st_usurper rpg_bg matches 0.. run scoreboard players set #st_usurper rpg_bg 0
execute unless score #cd_usurper rpg_bg matches 0.. run scoreboard players set #cd_usurper rpg_bg 0
execute unless score #nat_usurper rpg_bg matches 0.. run scoreboard players set #nat_usurper rpg_bg 0
execute unless score #q1_usurper rpg_bg matches 0.. run scoreboard players set #q1_usurper rpg_bg 0
execute unless score #q2_usurper rpg_bg matches 0.. run scoreboard players set #q2_usurper rpg_bg 0
execute unless score #q3_usurper rpg_bg matches 0.. run scoreboard players set #q3_usurper rpg_bg 0
execute unless score #qw_usurper rpg_bg matches 0.. run scoreboard players set #qw_usurper rpg_bg 0
execute unless score #seq_usurper rpg_bg matches 0.. run scoreboard players set #seq_usurper rpg_bg 0
execute unless score #fxn_usurper rpg_bg matches 0.. run scoreboard players set #fxn_usurper rpg_bg 0
execute unless score #st_michael rpg_bg matches 0.. run scoreboard players set #st_michael rpg_bg 0
execute unless score #cd_michael rpg_bg matches 0.. run scoreboard players set #cd_michael rpg_bg 0
execute unless score #nat_michael rpg_bg matches 0.. run scoreboard players set #nat_michael rpg_bg 0
execute unless score #q1_michael rpg_bg matches 0.. run scoreboard players set #q1_michael rpg_bg 0
execute unless score #q2_michael rpg_bg matches 0.. run scoreboard players set #q2_michael rpg_bg 0
execute unless score #q3_michael rpg_bg matches 0.. run scoreboard players set #q3_michael rpg_bg 0
execute unless score #qw_michael rpg_bg matches 0.. run scoreboard players set #qw_michael rpg_bg 0
execute unless score #seq_michael rpg_bg matches 0.. run scoreboard players set #seq_michael rpg_bg 0
execute unless score #fxn_michael rpg_bg matches 0.. run scoreboard players set #fxn_michael rpg_bg 0
execute unless score #st_lucifer rpg_bg matches 0.. run scoreboard players set #st_lucifer rpg_bg 0
execute unless score #cd_lucifer rpg_bg matches 0.. run scoreboard players set #cd_lucifer rpg_bg 0
execute unless score #nat_lucifer rpg_bg matches 0.. run scoreboard players set #nat_lucifer rpg_bg 0
execute unless score #q1_lucifer rpg_bg matches 0.. run scoreboard players set #q1_lucifer rpg_bg 0
execute unless score #q2_lucifer rpg_bg matches 0.. run scoreboard players set #q2_lucifer rpg_bg 0
execute unless score #q3_lucifer rpg_bg matches 0.. run scoreboard players set #q3_lucifer rpg_bg 0
execute unless score #qw_lucifer rpg_bg matches 0.. run scoreboard players set #qw_lucifer rpg_bg 0
execute unless score #seq_lucifer rpg_bg matches 0.. run scoreboard players set #seq_lucifer rpg_bg 0
execute unless score #fxn_lucifer rpg_bg matches 0.. run scoreboard players set #fxn_lucifer rpg_bg 0
execute unless score #th_s1 rpg_bg matches 0.. run scoreboard players set #th_s1 rpg_bg 0
execute unless score #th_cd1 rpg_bg matches 0.. run scoreboard players set #th_cd1 rpg_bg 0
execute unless score #th_lit1 rpg_bg matches 0.. run scoreboard players set #th_lit1 rpg_bg 0
execute unless score #em_hp1 rpg_bg matches 0.. run scoreboard players set #em_hp1 rpg_bg 0
execute unless score #em_exp1 rpg_bg matches 0.. run scoreboard players set #em_exp1 rpg_bg 0
execute unless score #th_s2 rpg_bg matches 0.. run scoreboard players set #th_s2 rpg_bg 0
execute unless score #th_cd2 rpg_bg matches 0.. run scoreboard players set #th_cd2 rpg_bg 0
execute unless score #th_lit2 rpg_bg matches 0.. run scoreboard players set #th_lit2 rpg_bg 0
execute unless score #em_hp2 rpg_bg matches 0.. run scoreboard players set #em_hp2 rpg_bg 0
execute unless score #em_exp2 rpg_bg matches 0.. run scoreboard players set #em_exp2 rpg_bg 0
execute unless score #th_s3 rpg_bg matches 0.. run scoreboard players set #th_s3 rpg_bg 0
execute unless score #th_cd3 rpg_bg matches 0.. run scoreboard players set #th_cd3 rpg_bg 0
execute unless score #th_lit3 rpg_bg matches 0.. run scoreboard players set #th_lit3 rpg_bg 0
execute unless score #em_hp3 rpg_bg matches 0.. run scoreboard players set #em_hp3 rpg_bg 0
execute unless score #em_exp3 rpg_bg matches 0.. run scoreboard players set #em_exp3 rpg_bg 0
execute unless score #th_s4 rpg_bg matches 0.. run scoreboard players set #th_s4 rpg_bg 0
execute unless score #th_cd4 rpg_bg matches 0.. run scoreboard players set #th_cd4 rpg_bg 0
execute unless score #th_lit4 rpg_bg matches 0.. run scoreboard players set #th_lit4 rpg_bg 0
execute unless score #em_hp4 rpg_bg matches 0.. run scoreboard players set #em_hp4 rpg_bg 0
execute unless score #em_exp4 rpg_bg matches 0.. run scoreboard players set #em_exp4 rpg_bg 0
execute unless score #th_s5 rpg_bg matches 0.. run scoreboard players set #th_s5 rpg_bg 0
execute unless score #th_cd5 rpg_bg matches 0.. run scoreboard players set #th_cd5 rpg_bg 0
execute unless score #th_lit5 rpg_bg matches 0.. run scoreboard players set #th_lit5 rpg_bg 0
execute unless score #em_hp5 rpg_bg matches 0.. run scoreboard players set #em_hp5 rpg_bg 0
execute unless score #em_exp5 rpg_bg matches 0.. run scoreboard players set #em_exp5 rpg_bg 0
execute unless score #th_s6 rpg_bg matches 0.. run scoreboard players set #th_s6 rpg_bg 0
execute unless score #th_cd6 rpg_bg matches 0.. run scoreboard players set #th_cd6 rpg_bg 0
execute unless score #th_lit6 rpg_bg matches 0.. run scoreboard players set #th_lit6 rpg_bg 0
execute unless score #em_hp6 rpg_bg matches 0.. run scoreboard players set #em_hp6 rpg_bg 0
execute unless score #em_exp6 rpg_bg matches 0.. run scoreboard players set #em_exp6 rpg_bg 0
execute unless score #th_s7 rpg_bg matches 0.. run scoreboard players set #th_s7 rpg_bg 0
execute unless score #th_cd7 rpg_bg matches 0.. run scoreboard players set #th_cd7 rpg_bg 0
execute unless score #th_lit7 rpg_bg matches 0.. run scoreboard players set #th_lit7 rpg_bg 0
execute unless score #em_hp7 rpg_bg matches 0.. run scoreboard players set #em_hp7 rpg_bg 0
execute unless score #em_exp7 rpg_bg matches 0.. run scoreboard players set #em_exp7 rpg_bg 0
schedule function rpg:bossgen/sec 20t
execute if score #bq_st rpg_bg matches 1.. run schedule function rpg:bossgen/q/tick 1t
