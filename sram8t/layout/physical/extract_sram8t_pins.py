import pya

GDS = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"

ly = pya.Layout()
ly.read(GDS)

top = ly.cell("SRAM8T_TOPOLOGICAL_PLACEMENT")

metal1 = ly.layer(8, 0)
poly = ly.layer(5, 0)

print("=== TERMINAIS DOS TRANSISTORES ===")

for inst in top.each_inst():
    cell = inst.cell
    trans = inst.trans

    print(f"\n{cell.name} | {trans}")

    for layer, nome in [(metal1, "Metal1"), (poly, "GatPoly")]:
        iterator = cell.begin_shapes_rec(layer)
        shapes = []

        while not iterator.at_end():
            shape = iterator.shape()
            if shape.is_box():
                box = pya.ICplxTrans(trans) * iterator.trans() * shape.box
                shapes.append(box)
            iterator.next()

        print(f"{nome}:")
        for b in shapes:
            print(f"  {b}")
