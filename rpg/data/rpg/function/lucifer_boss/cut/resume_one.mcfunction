tag @s remove rpg.lub.paused
execute unless entity @s[tag=rpg.lub.was_noai] run data merge entity @s {NoAI:0b}
execute unless entity @s[tag=rpg.lub.was_inv] run data merge entity @s {Invulnerable:0b}
tag @s remove rpg.lub.was_noai
tag @s remove rpg.lub.was_inv
