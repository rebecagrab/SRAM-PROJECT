crashbackups stop
drc off
locking disable
box 0 0 0 0
load M8_NMOS_READ
select top cell
extract path extfiles
extract style ngspice()
extract all
ext2spice lvs
ext2spice -p extfiles
quit -noprompt
