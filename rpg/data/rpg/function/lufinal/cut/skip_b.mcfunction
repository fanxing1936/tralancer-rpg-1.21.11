# 跳过 B 也要留下：路西法灰白虚影跪在西北
execute unless entity @e[tag=rpg.luf.phantom,limit=1] positioned ~-36.03 ~ ~-25.25 run summon minecraft:vindicator ~ ~ ~ {Tags:["rpg.pr.w.lucifer","rpg.luf.actor","rpg.luf.phantom"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[-54.9751f,0f],attributes:[{id:"minecraft:scale",base:0.0625}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
schedule function rpg:lufinal/cut/phantom_kneel 2t
function rpg:lufinal/music/play {n:3}
