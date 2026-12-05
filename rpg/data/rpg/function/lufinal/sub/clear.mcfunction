# 仅停止当前终战台词，保留其他 voice 事件
execute if score #subn rpg_lufinal matches 1 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l01
execute if score #subn rpg_lufinal matches 2 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l02
execute if score #subn rpg_lufinal matches 3 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l03
execute if score #subn rpg_lufinal matches 4 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l04
execute if score #subn rpg_lufinal matches 5 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l05
execute if score #subn rpg_lufinal matches 6 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l06
execute if score #subn rpg_lufinal matches 7 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l07
execute if score #subn rpg_lufinal matches 8 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l08
execute if score #subn rpg_lufinal matches 9 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l09
execute if score #subn rpg_lufinal matches 10 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l10
execute if score #subn rpg_lufinal matches 11 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l11
execute if score #subn rpg_lufinal matches 12 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l12
execute if score #subn rpg_lufinal matches 13 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l13
execute if score #subn rpg_lufinal matches 14 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l14
execute if score #subn rpg_lufinal matches 15 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l15
execute if score #subn rpg_lufinal matches 16 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l16
execute if score #subn rpg_lufinal matches 17 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l17
execute if score #subn rpg_lufinal matches 18 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l18
execute if score #subn rpg_lufinal matches 19 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l19
execute if score #subn rpg_lufinal matches 20 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l20
execute if score #subn rpg_lufinal matches 21 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l21
execute if score #subn rpg_lufinal matches 22 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l22
execute if score #subn rpg_lufinal matches 23 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l23
execute if score #subn rpg_lufinal matches 24 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l24
execute if score #subn rpg_lufinal matches 25 run stopsound @a[tag=rpg.luf.aud] voice rpg:vo.lufinal.l25
scoreboard players set #sub rpg_lufinal 0
scoreboard players set #subn rpg_lufinal 0
data remove storage rpg:lufinal q
bossbar set rpg:lufinal_zh visible false
bossbar set rpg:lufinal_en visible false
