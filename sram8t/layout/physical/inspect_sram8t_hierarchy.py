import pya

ly = pya.Layout()
ly.read("SRAM8T_TOPOLOGICAL_PLACEMENT.gds")

top = ly.cell("SRAM8T_TOPOLOGICAL_PLACEMENT")
print("TOP:", top.name)

for inst in top.each_inst():
    cell = inst.cell
    print(
        "Instance:",
        inst.cell.name,
        "| Master:",
        cell.name,
        "| BBox:",
        cell.bbox(),
        "| Transform:",
        inst.trans
    )
