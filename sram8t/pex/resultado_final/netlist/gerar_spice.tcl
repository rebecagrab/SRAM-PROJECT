gds read ../../../layout/physical/SRAM8T_FINAL.gds

load SRAM8T_FINAL
select top cell

extract path ../
extract do local
extract style ngspice()
extract all

puts "\n=== EXTRAINDO RESISTENCIAS ==="
extresist tolerance 10
extresist

puts "\n=== CONFIGURANDO SPICE ==="
ext2spice lvs
ext2spice cthresh 0
ext2spice extresist on

puts "\n=== GERANDO NETLIST ==="
ext2spice

puts "\n=== PROCESSO CONCLUIDO ==="
quit -noprompt
