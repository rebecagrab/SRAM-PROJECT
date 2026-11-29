import pya

ly = pya.Layout()
ly.read("SRAM8T_COMPACT_V3.gds")
top = ly.cell("SRAM8T_COMPACT_V3")

print("TOP:", top.name)
print("BBox total (DBU):", top.bbox())
print("BBox total (um):", top.bbox().width()*ly.dbu, "x", top.bbox().height()*ly.dbu)
print("Instancias:", sum(1 for _ in top.each_inst()))

for inst in top.each_inst():
    b = inst.cell.bbox().transformed(inst.trans)
    print(inst.cell.name, "->", b)

print("\nLabels:")
for li in ly.layer_indexes():
    info = ly.get_info(li)
    if (info.layer, info.datatype) == (100,0):
        for s in top.shapes(li).each():
            if s.is_text():
                print(s.text.string, s.text.trans)
