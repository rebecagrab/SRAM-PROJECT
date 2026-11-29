import pya

SOURCE = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"
OUTPUT = "SRAM8T_ROUTED.gds"

ly = pya.Layout()
ly.read(SOURCE)

top = ly.cell("SRAM8T_TOPOLOGICAL_PLACEMENT")
if top is None:
    raise RuntimeError("Top cell nao encontrada")

# Camadas SG13G2
metal1 = ly.layer(8, 0)
metal2 = ly.layer(10, 0)
via1   = ly.layer(9, 0)
labels = ly.layer(100, 0)

# Largura das trilhas: 0.10 um
W = 100

def wire(x1, y1, x2, y2, layer):
    if x1 != x2 and y1 != y2:
        raise ValueError("Rota deve ser ortogonal")

    box = pya.Box(
        min(x1, x2) - W // 2,
        min(y1, y2) - W // 2,
        max(x1, x2) + W // 2,
        max(y1, y2) + W // 2
    )
    top.shapes(layer).insert(box)

def label(name, x, y):
    top.shapes(labels).insert(pya.Text(name, pya.Trans(x, y)))

# Barramentos
wire(-500, 3000, 11500, 3000, metal2)
label("VDD", -400, 3000)

wire(-500, -500, 11500, -500, metal2)
label("GND", -400, -500)

# Sinais - corredores de roteamento
signal_tracks = {
    "Q":   1200,
    "QB":  1800,
    "BL":  2600,
    "BLB": 3200,
    "RBL":  3800,
    "RWL":  4400,
    "WWL":  5000,
}

for net, y in signal_tracks.items():
    wire(0, y, 11000, y, metal2)
    label(net, 100, y)

ly.write(OUTPUT)

print("Arquivo criado:", OUTPUT)
print("SRAM8T routing candidate generated")
