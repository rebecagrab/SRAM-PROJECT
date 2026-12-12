# Atualização – Desenvolvimento do Layout da SRAM 8T

## Etapa realizada: Exploração inicial do layout do transistor NMOS

Inicialmente, foi realizada a exploração do ambiente de layout físico utilizando a ferramenta Magic, com a tecnologia IHP SG13G2.

Durante os testes, foram encontrados problemas relacionados à manipulação de células, hierarquia e execução de comandos. Após essa etapa, optou-se pela migração do desenvolvimento físico para o **KLayout**, visando dar continuidade à construção do layout.

## Transição para o KLayout

O ambiente de desenvolvimento passou a utilizar:

- **KLayout 0.30.13**
- **PDK IHP SG13G2**
- Scripts Python para geração automatizada de geometrias
- Arquivos GDSII para armazenamento e evolução do layout

Foram identificadas as camadas físicas utilizadas no processo, incluindo:

- Active (`Activ`) — 1/0
- GatePoly (`GatPoly`) — 5/0
- Contact (`Cont`) — 6/0
- Metal1 — 8/0

## Etapa 1 — Floorplan inicial da SRAM8T

Foi criado o primeiro floorplan da SRAM8T, com organização inicial da área de layout, regiões destinadas aos blocos e indicação das áreas de leitura e escrita.

Arquivo gerado:

`sram8t_layout_stage1.gds`

O floorplan serve como base visual e organizacional para o desenvolvimento da estrutura física da célula.

## Etapa 2 — Geometria de teste NMOS

Foi desenvolvida uma primeira geometria experimental de NMOS utilizando as camadas físicas identificadas no PDK.

Arquivo:

`nmos_test_stage2.gds`

Essa etapa teve como objetivo iniciar a construção física do transistor e observar a sobreposição e organização das camadas no KLayout.

## Etapa 3 — Evolução da geometria NMOS

Foi criada uma segunda versão da geometria NMOS, avançando na organização das regiões Active, GatePoly e Metal1.

Arquivo gerado:

`nmos_stage3.gds`

Também foi criado o script de geração:

`build_nmos_stage3.py`

A geometria permanece experimental e ainda precisa passar por validações de regras de projeto, dimensões, contatos e conectividade.

## Scripts desenvolvidos

Os scripts utilizados para geração e construção das geometrias foram preservados no diretório:

`sram8t/layout/physical/`

Arquivos principais:

- `build_layout.py`
- `build_nmos.py`
- `build_nmos_stage3.py`

A utilização de scripts permite reproduzir e modificar as geometrias sem depender exclusivamente de desenho manual.

## Arquivos gerados

| Arquivo | Descrição |
|---|---|
| `SRAM8T_TOP.gds` | Layout inicial/floorplan |
| `sram8t_layout_stage1.gds` | Floorplan da SRAM8T |
| `nmos_test_stage2.gds` | Geometria NMOS experimental — estágio 2 |
| `nmos_stage3.gds` | Geometria NMOS experimental — estágio 3 |

## Backup e versionamento

Em 22/11/2026, os arquivos gerados, scripts e backup foram adicionados ao repositório Git.

Backup:

`backups/sram8t_2026-11-22.tar.gz`

Commit:

`28fb86a` — Add SRAM8T physical layout stages and backup

As alterações foram integradas aos commits existentes no repositório remoto e enviadas com sucesso para o GitHub, sincronizando a branch `main`.

## Estado atual do projeto

- KLayout 0.30.13 configurado para desenvolvimento de layout.
- Tecnologia IHP SG13G2 carregada.
- Floorplan inicial SRAM8T gerado.
- Geometrias experimentais de NMOS nos estágios 2 e 3 geradas.
- Scripts Python preservados para reprodução.
- Arquivos GDS salvos no repositório.
- Backup criado.
- GitHub sincronizado.

**Status:** desenvolvimento do layout físico em andamento. As geometrias atuais são experimentais, não estando ainda validadas por DRC ou LVS.

## Próxima etapa

Continuar o desenvolvimento da geometria NMOS no KLayout, ajustando dimensões e estrutura física para uma representação mais consistente com as regras do PDK IHP SG13G2.

Após validar a geometria do transistor, avançar para a construção e integração dos dispositivos que compõem a célula SRAM8T, incluindo inversores cruzados, transistores de acesso e estrutura de leitura.

---

# Etapa 4 — Posicionamento topológico, roteamento e validação física

**Data: 29/11/2026**

Nesta etapa, o desenvolvimento avançou da construção individual de dispositivos para a organização topológica e integração física dos transistores da SRAM8T.

### 4.1 — Posicionamento topológico

Foi desenvolvido um posicionamento topológico dos dispositivos da SRAM8T, buscando organizar os transistores de acordo com a estrutura funcional do circuito.

Arquivo:

`SRAM8T_TOPOLOGICAL_PLACEMENT.gds`

O layout passou a possuir estrutura hierárquica, incluindo células internas associadas aos dispositivos.

Top cell identificada:

`SRAM8T_TOPOLOGICAL_PLACEMENT`

Células internas identificadas:

- `M8_NMOS_READ`
- `M4_PMOS_PULLUP`

### 4.2 — Desenvolvimento do roteamento

Foi desenvolvido o script de roteamento:

`route_candidate.py`

O script utiliza o posicionamento topológico como base para construir as conexões físicas entre os dispositivos e gerar o candidato de roteamento.

Arquivo principal gerado:

`SRAM8T_ROUTE_CANDIDATE.gds`

Foram preservadas versões anteriores, scripts de roteamento e arquivos de backup para permitir recuperação e comparação entre versões.

### 4.3 — Verificação DRC

Foram realizadas rodadas de verificação de regras de projeto utilizando o fluxo do PDK IHP SG13G2.

A quantidade inicial de marcadores DRC era de **167 violações**. Após ajustes no roteamento e na geometria, a quantidade foi reduzida para **65 marcadores**.

Principais grupos de violações remanescentes:

| Regra | Quantidade |
|---|---:|
| M2.c1 | 22 |
| V1.b | 12 |
| M2.b | 10 |
| M2.a | 5 |
| Gat.e | 2 |
| M1.d | 2 |
| Outras regras | 12 |
| **Total** | **65** |

Os problemas remanescentes estão concentrados principalmente em regras de espaçamento, largura, enclosure e geometria de vias e metais.

**Status DRC:** redução significativa das violações, mas o layout ainda não está DRC clean.

### 4.4 — Extração da netlist do layout

Foi utilizado o fluxo oficial LVS do KLayout/PDK IHP SG13G2 para realizar a extração dos dispositivos e conexões do layout.

A extração foi executada em modo `NET_ONLY`, gerando uma netlist a partir do layout, sem realizar a comparação com o esquemático.

Arquivo extraído:

`LVS_SRAM8T_EXTRACTION/SRAM8T_ROUTE_CANDIDATE_extracted.cir`

Resultado da extração:

| Dispositivo | Quantidade |
|---|---:|
| NMOS | 6 |
| PMOS | 2 |
| **Total** | **8 MOS** |

A extração reconheceu oito dispositivos MOS, correspondentes à quantidade esperada para a SRAM8T.

Entretanto, a quantidade de dispositivos reconhecidos não garante a correta conectividade elétrica. A netlist extraída apresentou conexões que precisam ser investigadas, especialmente nos terminais dos NMOS e na estrutura de contatos de gate.

**Status da extração:** concluída, com reconhecimento dos oito MOSFETs.

### 4.5 — Tentativas de comparação LVS

Foi iniciada a comparação entre o layout físico e a netlist SPICE de referência.

Netlist esquemática utilizada:

`sram8t/schematic/simulations/sram8t.spice`

Topologia de referência:

- 6 NMOS
- 2 PMOS
- 8 transistores no total
- Célula SRAM8T com armazenamento, acesso de escrita e circuito de leitura

Durante a comparação física, o fluxo apresentou erro de correspondência da top cell.

Erro identificado:

`Can't find a schematic counterpart for the top cell SRAM8T_TOPOLOGICAL_PLACEMENT`

O nome da top cell do layout é diferente do nome do subcircuito do esquemático:

| Layout | Esquemático |
|---|---|
| `SRAM8T_TOPOLOGICAL_PLACEMENT` | `sram8t` |

O fluxo não conseguiu estabelecer automaticamente a correspondência entre os circuitos, impedindo a conclusão da comparação LVS.

Também foi realizada uma tentativa de comparação entre netlists utilizando `--layout_netlist`. Essa execução gerou resultado `FAIL` (`Netlists don't match`), porém utilizou um layout dummy para a execução do fluxo, não representando uma comparação LVS física válida do GDS.

### 4.6 — Ambiente LVS

Foi identificado e utilizado o runset oficial do PDK:

`$PDK/libs.tech/klayout/tech/lvs/run_lvs.py`

O ambiente conseguiu executar o processo de extração com o módulo Python do KLayout utilizando:

`PYTHONPATH=/usr/lib/klayout/pymod`

O executável Netgen não foi encontrado no ambiente por meio de `command -v netgen`.

### 4.7 — Arquivos e scripts da etapa

Principais arquivos produzidos ou utilizados:

- `SRAM8T_TOPOLOGICAL_PLACEMENT.gds`
- `SRAM8T_ROUTE_CANDIDATE.gds`
- `route_candidate.py`
- `SRAM8T_ROUTE_CANDIDATE_extracted.cir`
- `SRAM8T_GEOMETRY_REPORT.csv`
- `SRAM8T_NET_CONNECTIONS.csv`
- `extract_sram8t_pins.py`
- `gate_contacts.py`
- `inspect_devices_geometry.py`
- `inspect_pin_shapes.py`
- `inspect_sram8t_hierarchy.py`

Diretórios de execução e diagnóstico:

- `DRC_RUN/`
- `DRC_RUN_2/`
- `LVS_SRAM8T_EXTRACTION/`
- `LVS_SRAM8T_COMPARISON/`
- `LVS_SRAM8T_FINAL/`
- `LVS_SRAM8T_PHYSICAL/`

Arquivos de backup e versões anteriores foram preservados.

### 4.8 — Práticas técnicas estabelecidas

Durante esta etapa, foram estabelecidas as seguintes práticas para o desenvolvimento físico:

1. Preservar arquivos GDS anteriores antes de qualquer correção.
2. Não sobrescrever backups ou versões funcionais sem autorização.
3. Separar scripts de geração, verificação e roteamento.
4. Registrar os resultados de cada rodada de DRC.
5. Não considerar o DRC aprovado enquanto existirem violações.
6. Diferenciar extração de netlist de comparação LVS.
7. Não considerar uma execução com layout dummy como validação física.
8. Confirmar a correspondência das top cells antes de interpretar resultados LVS.
9. Conferir a conectividade dos terminais dos dispositivos, não apenas a quantidade de MOS extraídos.
10. Não declarar LVS PASS sem uma comparação real concluída e confirmada.
11. Executar comandos de diagnóstico de forma controlada, evitando alterações desnecessárias nos arquivos do projeto.
12. Manter o fluxo de trabalho reproduzível e documentado.

### 4.9 — Estado atual do projeto

- Posicionamento topológico SRAM8T desenvolvido.
- Estrutura hierárquica presente no GDS.
- Candidato de roteamento gerado.
- Scripts de roteamento preservados.
- Redução de 167 para 65 marcadores DRC.
- Extração LVS realizada com reconhecimento de 8 MOS.
- Netlist extraída gerada.
- Comparação LVS física ainda não concluída.
- Correspondência entre top cell do layout e subcircuito SPICE pendente.
- Netgen não identificado no PATH do ambiente.
- Arquivos e versões de trabalho preservados para continuidade.

**Status geral:** desenvolvimento do layout físico e roteamento em andamento. A extração de dispositivos foi realizada com sucesso, mas a validação DRC e LVS ainda não foi concluída.

### 4.10 — Próximas etapas

1. Resolver a correspondência entre top cell do layout e subcircuito SPICE.
2. Estabelecer um fluxo LVS comparativo válido.
3. Analisar a conectividade dos dispositivos extraídos, especialmente os contatos de gate e os nós dos NMOS.
4. Corrigir o roteamento com base nos resultados de conectividade.
5. Reduzir as violações DRC remanescentes.
6. Reexecutar DRC e LVS após as correções.
7. Buscar uma validação física consistente da SRAM8T antes de considerar o layout final.

### Atualização de progresso — SRAM8T Physical Design

**Status:** Layout físico em andamento — checkpoint salvo.

- Layout físico da célula SRAM8T desenvolvido.
- Roteamento físico realizado.
- DRC concluído na etapa atual do projeto.
- Etapa de LVS trabalhada; correspondência de circuitos (*alignment*) permanece como pendência de validação formal.
- Arquivos de layout e resultados de trabalho preservados.
- **Próxima etapa prevista no cronograma: PEX (Parasitic Extraction)** — extração das resistências e capacitâncias parasitas do layout para posterior simulação pós-layout.

**Próxima atividade:** iniciar a extração parasitária, conforme o cronograma do projeto, e utilizar os resultados para avaliar o comportamento elétrico pós-layout.

> Observação: o LVS não deve ser registrado como PASS formal, pois o último log apresentou falha de correspondência entre topcells e não chegou à comparação completa.


---

# Etapa 5 — Extração de parasitários (PEX)

**Data: 06/12/2026**

Nesta etapa foi iniciado o fluxo de extração de capacitâncias e resistências parasitas do layout da SRAM8T, utilizando a ferramenta Magic e o PDK IHP SG13G2.

### 5.1 — Ambiente de extração

- **Ferramenta:** Magic VLSI 8.3.642
- **PDK:** IHP Open PDK — SG13G2
- **Layout de referência:** `SRAM8T_FINAL.gds`
- **Estilo de extração:** `ngspice()`

Foi utilizada a configuração de tecnologia do PDK para realizar a extração.

### 5.2 — Extração hierárquica

Foi executada a extração hierárquica do layout, com geração dos arquivos `.ext` e da netlist SPICE.

A netlist gerada apresentou 55 elementos capacitivos.

### 5.3 — Tentativas de extração resistiva

Foram realizadas tentativas de extração de resistências parasitas utilizando os comandos de extração de resistência do Magic.

Também foi testada uma execução com achatamento da hierarquia (*flatten*).

Nas netlists analisadas, não foram identificados elementos resistivos. Os arquivos `.res.ext` gerados não apresentaram dados de resistência extraída além da linha de escala.

### 5.4 — Resultado da PEX

| Parâmetro | Resultado |
|---|---|
| Capacitâncias parasitas | 55 elementos identificados |
| Resistências parasitas | Nenhum elemento identificado |
| Extração capacitiva | Obtida |
| Extração resistiva | Não concluída |
| Extração RC completa | Pendente |

**Status PEX:** parcial. Os resultados capacitivos foram obtidos, mas a extração resistiva ainda precisa ser resolvida. Portanto, a netlist atual não deve ser considerada uma extração RC completa.

### 5.5 — Arquivos e scripts relacionados

Foram gerados e preservados arquivos de extração, netlists SPICE, scripts TCL e resultados intermediários no diretório:

`sram8t/pex/`

Entre os arquivos relevantes estão:

- `SRAM8T_PEX.gds`
- `M8_NMOS_READ.ext`
- `M8_NMOS_READ.mag`
- `M8_NMOS_READ.spice`
- `gerar_spice.tcl`
- `run_pex.tcl`
- `run_pex_mag.tcl`
- `resultado_final/`
- `resultado_final/netlist/`
- `resultado_final/netlist/rc_completo/`

### 5.6 — Próximas atividades

1. Preparar o testbench SPICE para utilizar a netlist extraída.
2. Executar as simulações pós-layout com as capacitâncias disponíveis.
3. Comparar os resultados com as simulações anteriores.
4. Investigar posteriormente por que a extração resistiva não identificou resistores.
5. Atualizar este documento quando houver uma extração RC completa.

**Observação:** a conclusão desta etapa não altera os estados anteriores de DRC e LVS. As pendências de validação física permanecem registradas nas seções anteriores.

---

# Etapa 6 — Nova comparação LVS e inspeção geométrica

**Data: 12/12/2026**

### 6.1. Layout e netlist utilizados

Foi realizada uma nova tentativa de comparação entre o layout físico e a netlist de referência.

- Layout: `SRAM8T_TOPOLOGICAL_PLACEMENT.gds`
- Top cell: `SRAM8T_TOPOLOGICAL_PLACEMENT`
- Netlist: `sram8t_lvs.spice`
- Ferramenta: KLayout 0.30.13
- Modo: flat

### 6.2. Resultado

A extração identificou oito dispositivos MOS, sendo seis NMOS e dois PMOS.

A comparação apresentou:

`FAIL — Netlists don't match`

A análise da netlist extraída mostrou que os dispositivos foram reconhecidos, mas suas conexões elétricas não correspondem à topologia do esquemático.

O layout utilizado nessa execução é um posicionamento de dispositivos sem roteamento elétrico completo.

### 6.3. Inspeção das camadas

Foi inspecionada a geometria do transistor M8, incluindo Active, Gate Poly, Contact e Metal1.

Foram identificados dois contatos de difusão e a região de Gate em Poly. Não foram encontradas as camadas Via1 e Metal2 no dispositivo inspecionado.

A inspeção confirma a geometria local do transistor, mas não comprova a conectividade completa da célula.

### 6.4. Conclusão da etapa

A comparação LVS permanece reprovada. A extração dos oito dispositivos é um resultado intermediário e não representa validação elétrica da SRAM8T.

A próxima etapa do projeto será definida com foco na documentação dos resultados e no encerramento organizado da implementação física.
