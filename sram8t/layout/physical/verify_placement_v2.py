import pya

ly = pya.Layout()
ly.read("SRAM8T_PLACEMENT_V2.gds")

top = ly.cell("SRAM8T_PLACEMENT_V2")
print("GDS carregado:", bool(top))
print("Top cell:", top.name)
print("Instâncias:", sum(1 for _ in top.each_inst()))
print("Bounding box:", top.bbox())

print("\nMasters:")
for c in ly.each_cell():
    print("-", c.name, "bbox:", c.bbox())

print("\nLabels:")
for li in ly.layer_indexes():
    info = ly.get_info(li)
    if (info.layer, info.datatype) == (100, 0):
        for s in top.shapes(li).each():
            if s.is_text():
                print("-", s.text.string)
