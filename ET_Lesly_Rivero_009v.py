
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese su opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida del 1 al 6")
        except:
            print("Debe ingresar un numero entero")

def buscar_codigo(codigo, diccionario):
    return codigo in diccionario

def unidades_por_categoria(categoria, productos, stock):
    total = 0
    categoria_may = categoria.lower()
    for codigo in productos:
        if productos[codigo][2].lower() == categoria_may:
            total = total + stock[codigo][1]
    print(f"Total unidades en categoria '{categoria}': {total}")

def busqueda_por_precio(p_min, p_max, productos, stock):
    lista = []
    for codigo in productos:
        precio = stock[codigo][0]
        stock_disponible = stock[codigo][1]
        if p_min <= precio <= p_max and stock_disponible > 0:
            nombre = productos[codigo][0]
            lista.append(f"{codigo}: {nombre} - ${precio} - Stock: {stock_disponible}")
    lista.sort()
    if len(lista) > 0:
        print("Productos encontrados:")
        for item in lista:
            print(item)
    else:
        print("No hay productos en ese rango de precio")

def actualizar_precio(codigo, nuevo_precio, stock):
    codigo_may = codigo.upper()
    if buscar_codigo(codigo_may, stock) == True:
        stock[codigo_may][0] = nuevo_precio
        return True
    else:
        return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorros, nuevo_precio, stock_disponibles, productos, stock):
    codigo_may = codigo.upper()
    if buscar_codigo(codigo_may, productos) == True:
        return False
    productos[codigo_may] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorros]
    stock[codigo_may] = [nuevo_precio, stock_disponibles]
    return True

def eliminar_producto(codigo, productos, stock):
    codigo_may = codigo.upper()
    if buscar_codigo(codigo_may, productos) == True:
        del stock[codigo_may]
        del productos[codigo_may]
        return True
    else:
        return False

productos = {
    "M001": ["Alimento Premium", "comida", "DogPlus", 10, True, False],
    "M002": ["Arena Aglomerante", "higiene", "CatClean", 8, False, False],
    "M003": ["Snack Dental", "snack", "BiteJoy", 1, True, True],
    "M004": ["Shampoo Suave", "higiene", "PetCare", 0.5, False, True],
    "M005": ["Correa Nylon", "accesorio", "Walpro", 0.3, True, False],
    "M006": ["Cama Mediana", "accesorio", "CozyPet", 2, False, False]
}

stock = {
    "M001": [32990, 12],
    "M002": [9990, 0],
    "M003": [5490, 25],
    "M004": [7990, 5],
    "M005": [11990, 7],
    "M006": [24990, 3]
}

while True:
    print("============= MENU PRINCIPAL=============")
    print("1. Unidades por categoria")
    print("2. Busqueda de producto por rango de precio")
    print("3. Actualizar precio del producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("==========================================")

    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categoria: ")
        unidades_por_categoria(categoria, productos, stock)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio minimo: "))
                p_max = int(input("Ingrese precio maximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Debe ingresar valores enteros mayores o iguales a 0 y p_min <= p_max")
            except:
                print("Debe ingresar valores enteros")
        busqueda_por_precio(p_min, p_max, productos, stock)

    elif opcion == 3:
        while True:
            codigo = input("Ingrese el codigo del producto: ")
            if buscar_codigo(codigo.upper(), productos) == True:
                break
            else:
                print("El codigo no existe")
        while True:
            try:
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
                if nuevo_precio > 0:
                    break
                else:
                    print("El precio debe ser mayor a 0")
            except:
                print("Debe ingresar un numero entero")
        if actualizar_precio(codigo, nuevo_precio, stock) == True:
            print("Precio actualizado correctamente")
        resp = input("¿Desea actualizar otro precio? s/n: ")
        while resp!= "s" and resp!= "n":
            resp = input("Debe ingresar s/n: ")

    elif opcion == 4:
        codigo = input("Ingrese codigo: ")
        nombre = input("Ingrese nombre: ")
        categoria = input("Ingrese la categoria: ")
        marca = input("Ingrese la marca: ")
        while True:
            try:
                peso = float(input("Ingrese el peso en kg: "))
                if peso > 0:
                    break
                else:
                    print("El peso debe ser mayor a 0")
            except:
                print("Debe ingresar un numero")

        imp = input("¿Es importado? s/n: ").lower()
        es_importado = True if imp == "s" else False

        cach = input("¿Es para cachorros? s/n: ").lower()
        es_para_cachorros = True if cach == "s" else False

        while True:
            try:
                nuevo_precio = int(input("Ingrese precio: "))
                stock_disponibles = int(input("Ingrese stock disponible: "))
                if nuevo_precio > 0 and stock_disponibles >= 0:
                    break
                else:
                    print("Precio debe ser > 0 y stock >= 0")
            except:
                print("Debe ingresar numeros enteros")

        if agregar_producto(codigo, nombre, categoria, marca, peso, es_importado, es_para_cachorros, nuevo_precio, stock_disponibles, productos, stock):
            print("Producto agregado correctamente")
        else:
            print("El codigo ya existe")

    elif opcion == 5:
        codigo = input("Ingrese el codigo del producto a eliminar: ")
        if eliminar_producto(codigo, productos, stock) == True:
            print("Producto eliminado")
        else:
            print("Codigo no existe")

    elif opcion == 6:
        print("Programa finalizado")
        break

   


              
