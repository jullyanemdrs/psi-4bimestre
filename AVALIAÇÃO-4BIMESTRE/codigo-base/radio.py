"""Recebe o código exato. Devolva o registro ou None."""
def localizar(faixas, codigo):
    for item in faixas:
        if codigo == item[codigo]:
            return item

        return None

"""O número atual do painel está errado. Corrija o cálculo."""
def minutos_restantes(faixas):
    total=0

    for item in faixas:
        if item['tocada'] == False:
            total = total + item['minutos']

            return total
    

"""Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
def registrar(faixas, texto):
    codigo = texto.strip().upper()

    if codigo == '':
        return 'vazio'

    item = localizar

    if item == None:
        return 'inexistente'

    if faixas['tocada'] == True:
        return 'repetida'

    item ["tocada"] = True
    return 'ok'


    
    


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
