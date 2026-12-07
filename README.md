# SRAM-PROJECT

Projeto de desenvolvimento e estudo de uma SRAM 8T utilizando ferramentas de layout físico, simulação e validação de circuitos integrados.

## Projeto SRAM8T

O projeto contempla o desenvolvimento da célula SRAM8T, desde a concepção esquemática e simulação até o posicionamento físico dos dispositivos, roteamento e validação do layout.

### Tecnologias e ferramentas

- **PDK:** IHP Open PDK — SG13G2
- **Layout:** KLayout
- **Automação:** Python
- **Formato físico:** GDSII
- **Circuito:** SRAM 8T
- **Verificação:** DRC e LVS

## Documentação

- [Atualizações do Layout](docs/layout_update.md) — histórico do desenvolvimento físico, posicionamento, roteamento, verificações DRC/LVS e práticas técnicas.

## Status

**Em desenvolvimento.**

O layout topológico e o candidato de roteamento foram desenvolvidos. A extração de dispositivos foi realizada, porém o DRC ainda apresenta violações e a comparação LVS física permanece pendente. A etapa de PEX foi iniciada: foram identificados 55 elementos capacitivos, mas a extração resistiva ainda não foi concluída.

Consulte `docs/layout_update.md` para o histórico detalhado e o estado atual das atividades.
