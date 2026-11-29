import pya

GDS = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"

ly = pya.Layout()
ly.read(GDS)

top = ly.cell("SRAM8T_TOPOLOGICAL_PLACEMENT")

if top is None:
    raise RuntimeError("Top cell não encontrada")

layers = {
    "Metal1.drawing": (8, 0),
    "Metal1.pin": (8, 2),
    "GatPoly.drawing": (5, 0),
    "GatPoly.pin": (5, 2),
    "Activ.drawing": (1, 0),
}

print("=== SRAM8T: GEOMETRIA DOS DEVICES ===")
print("Top:", top.name)

for inst in top.each_inst():
    cell = inst.cell
    trans = inst.trans

    print(f"\n{'='*50}")
    print("INSTÂNCIA:", inst.cell.name)
    print("TRANSFORM:", trans)

    for name, (layer_num, datatype) in layers.items():
        li = ly.layer(layer_num, datatype)
        iterator = cell.shapes(li).each()

        boxes = []

        for shape in iterator:
            if shape.is_box():
                boxes.append(trans * shape.box)
            elif shape.is_polygon():
                boxes.append(trans * shape.polygon.bbox())
            elif shape.is_path():
                boxes.append(trans * shape.path.bbox())

        print(f"\n{name}: {len(boxes)} shapes")

        for box in boxes:
            print("  ", box)

print("\n=== FIM DA INSPEÇÃO ===")
