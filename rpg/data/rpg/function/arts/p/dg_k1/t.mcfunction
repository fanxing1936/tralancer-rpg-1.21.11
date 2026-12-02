scoreboard players set #mx_go rpg_art 1
scoreboard players set #mx_bk rpg_art 0
execute rotated as @s rotated ~ 0 positioned ^ ^ ^-1.3 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/dg_k1/tpb
execute if score #mx_bk rpg_art matches 0 facing entity @a[tag=rpg.art.me,limit=1] feet rotated ~ 0 positioned ^ ^ ^-1.3 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/dg_k1/tpf
execute if score #mx_bk rpg_art matches 0 unless entity @a[tag=rpg.art.me,distance=..3] run return 0
tag @s add rpg.art.hit
execute if score #mx_bk rpg_art matches 1 run function rpg:arts/p/dg_k1/hb
execute unless score #mx_bk rpg_art matches 1 run function rpg:arts/p/dg_k1/hf
