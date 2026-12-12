# SRAM8T — Status do Layout Físico

## 1. Objetivo

Desenvolver o layout físico da célula SRAM8T utilizando o PDK IHP SG13G2, com dispositivos MOS reais gerados por meio das PCells oficiais do processo.

O projeto está na etapa de implementação física, evoluindo da validação dos dispositivos para posicionamento topológico, interconexões e validação final.

## 2. Ambiente de desenvolvimento

- **PDK:** IHP Open PDK — SG13G2
- **Ferramenta de layout:** KLayout
- **Ambiente:** WSL / Ubuntu
- **Geração de dispositivos:** PCells oficiais SG13G2
- **Interface de geração:** Python / KLayout API / CNI

## 3. Topologia da SRAM8T

A célula possui oito transistores:

| Dispositivo | Tipo | Função |
|---|---|---|
| M1 | NMOS | Pull-down |
| M2 | NMOS | Pull-down |
| M3 | PMOS | Pull-up |
| M4 | PMOS | Pull-up |
| M5 | NMOS | Write access |
| M6 | NMOS | Write access |
| M7 | NMOS | Read port |
| M8 | NMOS | Read port |

Parâmetros utilizados na netlist de referência:

- Width (W): 0,15 µm
- Length (L): 0,13 µm
- Multiplicidade (m): 1
- Número de gates (ng): 1

## 4. Avanços realizados

### 4.1 Validação das PCells

Foi realizada a configuração do ambiente para acesso às bibliotecas de dispositivos do PDK SG13G2.

Foi confirmada a instanciação dos PCells oficiais:

- NMOS — `sg13_lv_nmos`
- PMOS — `sg13_lv_pmos`

A geração dos dispositivos físicos foi testada e os arquivos GDS resultantes foram produzidos.

### 4.2 Geração dos dispositivos

Foi desenvolvido um fluxo em Python/KLayout para instanciação dos transistores e geração de arquivos GDS.

### 4.3 Array de dispositivos

Foi criado um array inicial contendo os oito dispositivos necessários para a SRAM8T, permitindo verificar a geração e organização das geometrias físicas.

### 4.4 Extração geométrica

Foram analisadas as geometrias geradas pelas PCells, incluindo as camadas relacionadas a:

- Active / Diffusion
- Gate Poly
- Contacts
- Metal 1
- Well e camadas específicas dos dispositivos

### 4.5 Placement preliminar

Foi gerada uma disposição preliminar dos dispositivos.

Esse placement ainda não representa a organização física otimizada da bitcell, nem possui todas as conexões elétricas implementadas.

## 5. Arquivos de desenvolvimento relevantes

Entre os arquivos gerados e utilizados nesta etapa estão:

- `SRAM8T_DEVICE_ARRAY.gds`
- `SRAM8T_COMPACT_PLACEMENT.gds`
- `teste_pcell_sg13_real.gds`
- `build_sram8t_device_array.py`
- `build_sram8t_compact.py`
- `catalogo_pcells.py`
- `extrair_geometria_devices.py`
- `teste_pcell_real.py`

Os arquivos são utilizados como artefatos de desenvolvimento e referência para a próxima etapa.

## 6. Próximas etapas

1. Definir placement baseado na topologia elétrica da SRAM8T.
2. Organizar os transistores para reduzir área e facilitar as conexões.
3. Implementar as interconexões internas Q e QB.
4. Implementar BL e BLB.
5. Implementar WWL.
6. Implementar o circuito de leitura RBL e RWL.
7. Planejar e conectar VDD e GND.
8. Executar o routing.
9. Realizar DRC.
10. Realizar LVS.
11. Gerar e validar o GDS final.

## 7. Estado atual

**Etapa atual:** Layout físico — geração de dispositivos e placement preliminar.

Os dispositivos reais do PDK já foram instanciados e exportados para GDS. A implementação ainda necessita de posicionamento baseado na topologia, roteamento e validações físicas.

Os arquivos atuais não devem ser considerados layout final, DRC-clean ou LVS-clean.

## 8. Ponto de retomada

A próxima atividade será a construção do placement topológico da SRAM8T, utilizando os oito dispositivos da netlist como referência, seguida pelo planejamento e execução das interconexões.

**Última atualização:** 23/11/2026.

## 9. Atualização — Extração de parasitários (PEX)

**Data:** 06/12/2026

### 9.1 Ambiente utilizado

- **Ferramenta:** Magic VLSI 8.3.642
- **PDK:** IHP Open PDK — SG13G2
- **Layout de referência:** `SRAM8T_FINAL.gds`
- **Etapa:** extração de parasitários para preparação da simulação pós-layout

### 9.2 Resultados obtidos

Foi executada a extração hierárquica do layout, com geração de arquivos `.ext` e netlists SPICE.

Na netlist gerada foram identificados:

- 55 elementos capacitivos (`C`);
- nenhum elemento resistivo (`R`) na saída analisada.

Também foram realizadas tentativas de extração resistiva, incluindo uma execução com achatamento da hierarquia (*flatten*). Essas tentativas não produziram resistores parasitas na netlist.

### 9.3 Limitação identificada

A extração atual permite trabalhar com os resultados capacitivos, mas não representa uma extração RC completa. A etapa de extração de resistências permanece pendente de investigação.

### 9.4 Estado da etapa

**PEX parcial:** extração capacitiva obtida; extração resistiva não concluída.

Os arquivos gerados foram preservados para análise e continuidade do fluxo de simulação SPICE.

### 9.5 Próximas atividades

1. Organizar a netlist SPICE extraída.
2. Preparar ou adaptar o testbench para simulação com os parasitários capacitivos disponíveis.
3. Executar as simulações pós-layout possíveis com os resultados atuais.
4. Manter a extração resistiva como pendência técnica, sem classificar o resultado como RC completo.

**Última atualização:** 06/12/2026.

---

## 10. Atualização — Diagnóstico de conectividade e LVS

**Data:** 12/12/2026

### 10.1. Ambiente de verificação

- Ferramenta: KLayout 0.30.13
- PDK: IHP Open PDK — SG13G2
- Fluxo: script de comparação LVS desenvolvido para o projeto
- Layout analisado: `SRAM8T_TOPOLOGICAL_PLACEMENT.gds`
- Netlist de referência: `sram8t/schematic/simulations/sram8t_lvs.spice`
- Modo de execução: flat

### 10.2. Resultado da extração

A extração física identificou oito dispositivos MOS:

- 6 NMOS;
- 2 PMOS.

As dimensões extraídas correspondem aos dispositivos previstos na arquitetura da célula.

Entretanto, a extração apresentou redes elétricas independentes para os terminais dos dispositivos, sem reproduzir as conexões necessárias entre os transistores e os sinais externos da SRAM8T.

Também foram identificadas limitações na conectividade dos terminais de bulk, especialmente na associação dos dispositivos PMOS à alimentação.

### 10.3. Resultado da comparação LVS

A comparação entre o layout e a netlist esquemática foi executada, apresentando:

`FAIL — Netlists don't match`

O resultado é compatível com o estado atual do arquivo analisado, que representa o posicionamento dos dispositivos, sem a implementação completa das interconexões elétricas.

Portanto, o reconhecimento dos oito dispositivos não representa aprovação LVS.

### 10.4. Inspeção geométrica dos dispositivos

Foi realizada inspeção das geometrias físicas nas camadas:

- Activ (1/0);
- GatPoly (5/0);
- Cont (6/0);
- Metal1 (8/0);
- Via1 (19/0);
- Metal2 (10/0).

A inspeção do dispositivo M8 confirmou a presença da região ativa, do Gate em Poly e dos contatos de difusão com Metal1. As camadas Via1 e Metal2 não estavam presentes na estrutura analisada.

### 10.5. Estado atualizado

- Oito dispositivos MOS reconhecidos pela extração.
- Posicionamento físico preliminar preservado.
- Conectividade elétrica completa ainda não implementada.
- Comparação LVS executada, com resultado FAIL.
- DRC do arquivo analisado nesta etapa ainda não comprovado.
- PEX RC completo permanece pendente.

**Status geral:** desenvolvimento físico em andamento. O arquivo `SRAM8T_TOPOLOGICAL_PLACEMENT.gds` não deve ser considerado layout roteado ou validado por LVS.

### 10.6. Próximo direcionamento

O desenvolvimento será concentrado no encerramento tecnicamente documentado da implementação física e na organização dos resultados de simulação para elaboração do artigo científico.
