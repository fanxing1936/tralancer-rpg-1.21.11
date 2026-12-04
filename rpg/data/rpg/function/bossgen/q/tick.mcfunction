execute unless score #bq_st rpg_bg matches 1.. run return 0
schedule function rpg:bossgen/q/tick 1t
execute if score #bq_st rpg_bg matches 1 run return run function rpg:bossgen/q/skirt_step with storage rpg:bossgen q
execute if score #bq_st rpg_bg matches 2 run return run function rpg:bossgen/q/run_batch with storage rpg:bossgen q
scoreboard players set #bq_st rpg_bg 0
