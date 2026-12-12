### Simulação funcional da SRAM 8T — IHP SG13G2

**Ambiente de simulação**
- Simulador: ngspice 47+
- Tecnologia: IHP SG13G2
- Modelos MOSFET: PSP 103.6
- Corner: Typical (TT)
- Tensão de alimentação: 1,2 V
- Análise: transiente
- Duração: 40 ns
- Passo de simulação: 10 ps

**Sequência testada**

Foi realizada uma sequência de leitura, escrita e nova leitura, com o objetivo de verificar a retenção do estado lógico e a resposta da bitline de leitura.

**Resultados obtidos**

| Parâmetro | Resultado |
|---|---:|
| Q antes da escrita | 1,200 V |
| QB antes da escrita | 0 V |
| Q após a escrita | 0 V |
| QB após a escrita | 1,200 V |
| RBL na primeira leitura | 0,524394 V |
| RBL na segunda leitura | 1,20149 V |
| Diferença entre as leituras | 0,677096 V |
| Potência média indicada | 6,8098 µW |

**Conclusão**

Os resultados indicam que a célula SRAM 8T conseguiu armazenar o estado inicial, realizar a inversão do estado lógico por meio da operação de escrita e manter o novo estado até o final da simulação. As duas leituras apresentaram respostas distintas na bitline RBL, demonstrando a diferenciação dos estados armazenados.

Esta etapa corresponde à simulação funcional em nível esquemático. A validação pós-layout, considerando os efeitos parasitários do circuito físico, permanece como etapa posterior.


## Atualização de progresso — 12/12/2026

Foi realizada uma nova etapa de diagnóstico da implementação física da SRAM8T utilizando o PDK IHP SG13G2 e o KLayout 0.30.13.

A extração física reconheceu os oito dispositivos MOS previstos na arquitetura, sendo seis NMOS e dois PMOS. Entretanto, a comparação LVS apresentou resultado FAIL devido à ausência de conectividade elétrica completa entre os dispositivos no layout de posicionamento analisado.

A inspeção geométrica também permitiu identificar as estruturas de Active, Gate Poly, contatos e Metal1 do transistor M8.

O projeto permanece com a implementação física em desenvolvimento, sem aprovação formal de DRC e LVS e sem extração RC completa.

Em paralelo, foi iniciada a organização dos resultados de simulação e da documentação técnica para elaboração do artigo científico em formato IEEE.
