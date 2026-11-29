import pya

ly = pya.Layout()
ly.read("SRAM8T_TOPOLOGICAL_PLACEMENT.gds")
top = ly.top_cell()
dbu = ly.dbu

for idx, inst in enumerate(top.each_inst()):
    cell = inst.cell
    trans = inst.trans
    print(f"\n===== INSTÂNCIA {idx} | MASTER {cell.name} =====")

    for layer_num in [5, 6, 8]:
        li = ly.layer(layer_num, 0)
        boxes = set()

        for shape in cell.shapes(li).each():
            if shape.is_box():
                b = trans * shape.box
                boxes.add((b.left, b.bottom, b.right, b.top))

        print(f"\nLayer {layer_num}/0:")
        for b in sorted(boxes):
            x1,y1,x2,y2 = [v*dbu for v in b]
            print(f"  Box=({x1:.3f},{y1:.3f})-({x2:.3f},{y2:.3f}) | centro=({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})")
