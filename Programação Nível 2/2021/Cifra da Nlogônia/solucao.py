# Temas utilizados: listas e ponteiros.

# Consoante ->
# 1. Ela mesma
# 2. Vogal mais próxima
# 3. Proxima consoante

# Lista com as letras do alfabeto do problema -> perceba que não há w e y
alfabeto = ['a', 'b', 'c', 'd', 'e', 'f', 'g',  'h',  'i', 'j', 'k', 'l', 'm',  'n' ,'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'x', 'z']

# Lista com as vogais
vogais = ['a','e','i','o','u']

# Função para realizar cifra de cada letra
def cifrar(letra):
    # A letra é uma vogal? se sim, não é necessário cifrá-la
    if letra in vogais:
        return letra
    
    # A letra não é uma vogal e está no alfabeto? Logo, é uma consoante que precisa ser cifrada
    elif letra in alfabeto:
        
        
        idx_letra = alfabeto.index(letra) # Indice da letra na lista das letras

        # Criação de dois ponteiros, inicialmente no indice da letra
        right = idx_letra
        left= idx_letra

        # Movimentando os dois ponteiros para encontrar a vogal mais próxima, respeitando 
        # os limites da lista alfabeto
        while True:
            
            if left > 0:
                left -= 1
                if alfabeto[left] in vogais:
                    vogal_proxima = alfabeto[left]
                    break
            if right < 23:
                right += 1
                if alfabeto[right] in vogais:
                    vogal_proxima = alfabeto[right]
                    break
        # Loop para encontrar a próxima consoante
        while True:
            if idx_letra < 23:
                idx_letra += 1
                if alfabeto[idx_letra] not in vogais:
                    break
                else:
                    pass

            else:
                break
        
        return f"{letra}{vogal_proxima}{alfabeto[idx_letra]}"
    else:
        return letra

n = input()
resultado = ""    
# Todas os caracteres do input devem passar pela função de cifra
for i in range(len(n)):
    resultado += cifrar(n[i])
print(resultado)
                    

