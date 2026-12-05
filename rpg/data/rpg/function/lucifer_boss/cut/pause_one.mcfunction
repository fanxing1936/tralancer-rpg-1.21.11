tag @s add rpg.lub.paused
execute if data entity @s {NoAI:1b} run tag @s add rpg.lub.was_noai
execute if data entity @s {Invulnerable:1b} run tag @s add rpg.lub.was_inv
data merge entity @s {Invulnerable:1b,NoAI:1b}
