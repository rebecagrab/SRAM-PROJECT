load M8_NMOS_READ
select top cell
extract do local
extract style ngspice()
extract cell M8_NMOS_READ
select top cell
ext2spice format ngspice
ext2spice
quit -noprompt
