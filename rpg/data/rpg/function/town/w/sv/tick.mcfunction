# 每刻处理 2 个探测点；探完了排序分国
execute if data storage rpg:town sv.p[0] run function rpg:town/w/sv/one
execute if data storage rpg:town sv.p[0] run function rpg:town/w/sv/one
execute unless data storage rpg:town sv.p[0] run function rpg:town/w/sv/finish
