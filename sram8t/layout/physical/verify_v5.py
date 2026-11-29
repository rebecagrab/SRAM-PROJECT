import pya

ly = pya.Layout()
ly.read("SRAM8T_INDIVIDUAL_V5.gds")
top = ly.cell("SRAM8T_INDIVIDUAL_V5")

print("GDS:", "OK")
print("Top:", top.name)
print("Instâncias:", sum(1 for _ in top.each_inst()))
print("Bounding box (um):", top.bbox().width()*ly.dbu, "x", top.bbox().height()*ly.dbu)

print("\nWrappers:")
for c in ly.each_cell():
    if c.name.endswith("_WRAPPER"):
        print(c.name, "instâncias:", sum(1 for _ in c.each_inst()))
