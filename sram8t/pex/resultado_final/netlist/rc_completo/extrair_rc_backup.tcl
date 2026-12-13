gds read /home/rebeca/projetos/sram/SRAM-PROJECT/sram8t/layout/physical/SRAM8T_FINAL.gds

load SRAM8T_FINAL
select top cell

extract path .
extract do local
extract do resistance

puts "\n=== EXTRAINDO HIERARQUIA E RESISTENCIAS ==="
extract all

select top cell
extresist tolerance 10
extresist all

puts "\n=== GERANDO NETLIST RC ==="
ext2spice lvs
ext2spice cthresh 0
ext2spice extresist on
ext2spice

puts "\n=== EXTRAÇÃO RC FINALIZADA ==="
quit -noprompt
