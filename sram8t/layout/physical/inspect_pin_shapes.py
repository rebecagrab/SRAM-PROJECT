import pya

ly = pya.Layout()
ly.read("SRAM8T_TOPOLOGICAL_PLACEMENT.gds")

for cell in ly.each_cell():
    if cell.name == "SRAM8T_TOPOLOGICAL_PLACEMENT":
        continue

    print(f"\n=== {cell.name} ===")

    for layer_num, datatype, name in [
        (5, 2, "Gate.pin"),
        (8, 2, "Metal1.pin"),
    ]:
        li = ly.layer(layer_num, datatype)
        shapes = list(cell.shapes(li).each())
        print(f"\n{name}: {len(shapes)} shapes")

        for shape in shapes:
            if shape.is_box():
                print("BOX", shape.box)
            elif shape.is_polygon():
                print("POLYGON", shape.polygon)
            elif shape.is_text():
                print("TEXT", shape.text.string, shape.text.trans)
            else:
                print("OTHER", shape)
