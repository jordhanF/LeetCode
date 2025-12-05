# 📦 Módulo 04 - Linked Lists

## Por que estudar Linked Lists?

Embora menos usadas diretamente em Python/JS, entender linked lists é 
FUNDAMENTAL para compreender:
- Alocação dinâmica de memória
- Ponteiros/referências
- Estruturas como Stacks, Queues, e Hashmaps
- Manipulação de estruturas encadeadas

## Conceitos-Chave

### Estrutura
```
Node: { val: any, next: Node | None }

Head → [1] → [2] → [3] → None
```

### Complexidades
| Operação | Array | Linked List |
|----------|-------|-------------|
| Acesso por índice | O(1) | O(n) |
| Inserção no início | O(n) | O(1) |
| Inserção no fim | O(1)* | O(n) ou O(1)** |
| Remoção | O(n) | O(1)*** |

\* Se array não está cheio
\** Se temos ponteiro para tail
\*** Se temos ponteiro para nó anterior

### Técnicas Importantes
1. **Dummy Head** - Nó fictício para simplificar edge cases
2. **Fast & Slow Pointers** - Detectar ciclos, encontrar meio
3. **Reversão** - Inverter os ponteiros next

## Exercícios

| # | Problema | Técnica |
|---|----------|---------|
| 1 | Reverse Linked List | Reversão básica |
| 2 | Linked List Cycle | Fast & Slow |
| 3 | Merge Two Sorted Lists | Dummy Head |
