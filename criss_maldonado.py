def val_texto(x):
    return x.strip() != ""

def val_clas(c):
    return c.upper() in ["E","T","M"]

def val_multi(x):
    return x.lower() in ('s','n')

def val_prec(x):
    try:
        return int(x) > 0
    except:
        return False

def val_stock(x):
    try:
        return int(x) >= 0
    except:
        return False

def busca_cod(cod, juegos):
    for k in juegos:
        if k.lower() == cod.lower():
            return True
    return False

def stock_por_plataf(plataforma, juegos, invent):
    total = 0
    for cod in juegos:
        try:
            if juegos[cod][1].lower() == plataforma.lower():
                total += invent.get(cod,[0,0])[1]
        except:
            pass
    print("El total de stock disponible es:", total)

def buscar_precio_rango(pmin, pmax, juegos, invent):
    lista = []
    for cod in juegos:
        pr = invent.get(cod,[0,0])[0]
        st = invent.get(cod,[0,0])[1]
        if pr >= pmin and pr <= pmax and st > 0:
            lista.append(juegos[cod][0] + "--" + cod)
    if len(lista) == 0:
        print("No hay juegos en ese rango de precios")
        return
    lista.sort()
    print('Juegos encontrados:')
    print(lista)

def actualiza_precio(codigo, nuevo, invent, juegos):
    c = codigo.upper()
    if not busca_cod(c, juegos):
        return False
    invent[c][0] = nuevo
    return True

def anadir_juego(codigo, titulo, plataforma, genero, clasif, multi_bool, editor, precio, stock, juegos, invent):
    c = codigo.upper()
    if busca_cod(c, juegos):
        return False
    juegos[c] = [titulo, plataforma, genero, clasif, multi_bool, editor]
    invent[c] = [precio, stock]
    return True

def borrar_juego(codigo, juegos, invent):
    c = codigo.upper()
    if not busca_cod(c, juegos):
        return False
    del juegos[c]
    del invent[c]
    return True

def mostrar_menu():
    print('\n===== MENU PRINCIPAL =====')
    print('1. Stock por plataforma')
    print('2. Buscar juegos por rango de precio')
    print('3. Actualizar precio de juego')
    print('4. Agregar juego')
    print('5. Eliminar juego')
    print('6. Salir')

def leer_opcion():
    try:
        o = int(input('Ingrese opcion: '))
        if o not in [1,2,3,4,5,6]:
            return 0
        return o
    except:
        return 0

# datos empiezan vacios, todo se agrega por menu
juegos = {}
invent = {}

while True:
    mostrar_menu()
    op = leer_opcion()
    if op == 1:
        plat = input('Ingrese plataforma a consultar: ')
        stock_por_plataf(plat, juegos, invent)
    elif op == 2:
        try:
            pmin = int(input('Ingrese precio minimo: '))
            pmax = int(input('Ingrese precio maximo: '))
            if pmin < 0 or pmax < 0 or pmin > pmax:
                print('Debe ingresar valores enteros validos')
                continue
        except:
            print('Debe ingresar valores enteros')
            continue
        buscar_precio_rango(pmin, pmax, juegos, invent)
    elif op == 3:
        r = 's'
        while r == 's':
            cod = input('Ingrese codigo del juego: ')
            try:
                nuevo = int(input('Ingrese nuevo precio: '))
                if not val_prec(nuevo):
                    print('Nuevo precio invalido')
                    continue
            except:
                print('Precio invalido')
                continue
            if actualiza_precio(cod, nuevo, invent, juegos):
                print('Precio actualizado')
            else:
                print('El codigo no existe')
            r = input('Desea actualizar otro precio (s/n)? ')
    elif op == 4:
        cod = input('Ingrese codigo del juego: ')
        if not val_texto(cod):
            print('Codigo invalido')
            continue
        tit = input('Ingrese titulo: ')
        if not val_texto(tit):
            print('Titulo invalido')
            continue
        plat = input('Ingrese plataforma: ')
        if not val_texto(plat):
            print('Plataforma invalida')
            continue
        gen = input('Ingrese genero: ')
        if not val_texto(gen):
            print('Genero invalido')
            continue
        clas = input('Ingrese clasificacion (E/T/M): ')
        if not val_clas(clas):
            print('Clasificacion invalida')
            continue
        multi = input('Es multiplayer? (s/n): ')
        if not val_multi(multi):
            print('Valor multiplayer invalido')
            continue
        multi_bool = (multi.lower() == 's')
        ed = input('Ingrese editor: ')
        if not val_texto(ed):
            print('Editor invalido')
            continue
        try:
            pr = int(input('Ingrese precio: '))
            if not val_prec(pr):
                print('Precio invalido')
                continue
        except:
            print('Precio invalido')
            continue
        try:
            st = int(input('Ingrese stock: '))
            if not val_stock(st):
                print('Stock invalido')
                continue
        except:
            print('Stock invalido')
            continue
        if anadir_juego(cod, tit, plat, gen, clas, multi_bool, ed, pr, st, juegos, invent):
            print('Juego agregado')
        else:
            print('El codigo ya existe')
    elif op == 5:
        cod = input('Ingrese codigo del juego a eliminar: ')
        if borrar_juego(cod, juegos, invent):
            print('Juego eliminado')
        else:
            print('El codigo no existe')
    elif op == 6:
        print('Programa finalizado')
        break
    else:
        print('Debe seleccionar una opcion valida')
