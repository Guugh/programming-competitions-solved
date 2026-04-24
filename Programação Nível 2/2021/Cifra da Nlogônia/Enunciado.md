# Cifra da Nlogônia

O rei da Nlogônia ordenou que todos os documentos importantes sejam "cifrados", para que apenas quem tem conhecimento da cifra possa lê-los (*cifrar um documento significa alterar o original modificando as letras de acordo com algum algoritmo de cifra*).

O rei decretou que o seguinte algoritmo deve ser usado para cifrar os documentos:

* **Cada consoante deve ser substituída por exatamente três letras, na seguinte ordem:**
    1.  A própria consoante (vamos chamar de *consoante original*);
    2.  A vogal mais próxima da consoante original no alfabeto, com a regra adicional de que se a consoante original está à mesma distância de duas vogais, então a vogal mais próxima do início do alfabeto é usada. Por exemplo, se a consoante original é *d*, a vogal que deve ser usada é *e*, pois esta é a vogal mais próxima; se a consoante original é *c*, a vogal que deve ser utilizada é *a*, porque *c* está à mesma distância de *a* e *e*, e *a* é mais próxima do início do alfabeto.
    3.  A consoante que segue a consoante original, na ordem do início ao fim do alfabeto. Por exemplo, se a consoante original é *d*, a consoante a ser utilizada é *f*. No caso de a consoante original ser *z*, deve ser utilizada a própria letra *z*.

* **As vogais não são modificadas.**

Nesta tarefa, o alfabeto é:
`a b c d e f g h i j k l m n o p q r s t u v x z`

e as vogais são:
`a e i o u`

### Exemplos
* A cifra da palavra "**ter**" é "**tuveros**" (`tuv-e-ros`).
* A cifra da palavra "**paz**" é "**poqazuz**" (`poq-a-zuz`).

O rei da Nlogônia procura por alguém que saiba escrever um programa que produza a cifra de uma palavra dada. Você pode ajudá-lo?

### Entrada
A entrada consiste de uma única linha contendo uma palavra composta apenas de letras minúsculas sem acento.

### Saída
Seu programa deve produzir uma única linha, contendo a palavra cifrada.

### Restrições
* A palavra tem pelo menos 1 e no máximo 30 caracteres.
* A palavra contém apenas letras minúsculas do alfabeto (`a-z`, note que as letras `w` e `y` não fazem parte do alfabeto).

---

Aqui estão os casos de teste extraídos do portal da OBI, formatados em tabelas para facilitar a visualização e colagem no seu ambiente de desenvolvimento:

---

## Casos de Teste - Cifra da Nlogônia


| Entrada (Input) | Saída (Output) |
| :--- | :--- |
| `ter` | `tuveros` |
| `rei` | `rosei` |
| `arteiro` | `arostuveiroso` |
