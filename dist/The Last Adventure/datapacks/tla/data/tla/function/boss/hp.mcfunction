$attribute @e[tag=giant,limit=1] max_health base set $(cap)
$data merge entity @e[tag=giant,limit=1] {Health:$(cap)f}
$bossbar set tla:giant max $(max)
$bossbar set tla:giant value $(max)
