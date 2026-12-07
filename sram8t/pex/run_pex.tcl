cd /home/rebeca/projetos/sram/SRAM-PROJECT/sram8t/pex

extract style ngspice()

gds read SRAM8T_PEX.gds
load SRAM8T_TOPOLOGICAL_PLACEMENT

extract all
ext2spice

quit -noprompt
