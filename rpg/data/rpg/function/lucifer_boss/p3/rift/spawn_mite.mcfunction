execute store result score #nm rpg_lub if entity @e[tag=rpg.lub.mite]
execute if score #nm rpg_lub matches 10.. run return 0
summon minecraft:endermite ~ ~ ~ {PersistenceRequired:1b,Health:12f,Tags:["rpg.lub.mite","rpg.lub.mob"],attributes:[{id:"minecraft:max_health",base:12f},{id:"minecraft:attack_damage",base:3f}]}
