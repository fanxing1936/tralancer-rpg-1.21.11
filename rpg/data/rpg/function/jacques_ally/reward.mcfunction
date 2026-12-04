# 雅克战胜利（at 战场中心）：首杀必掉圣殿誓约，重复击杀 10% 掉落（add_bossgen.py）
execute as @a[distance=..48,gamemode=!spectator,scores={rpg_bk_jacques=1}] run function rpg:jacques_ally/reward_one
execute as @a[distance=..48,gamemode=!spectator,scores={rpg_bk_jacques=2..}] if predicate {condition:"minecraft:random_chance",chance:0.1} run function rpg:jacques_ally/reward_one
