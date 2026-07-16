





def leer_opcion():
    while True:
        try:
            opcion = int(intput("ingrese su opcion"))
            if opcion >= 1 and opcion <= 6:
                    return opcion
            else:
                    print("debe seleccionar una opcion valida")
        except:
            print("deebe ingresar un numero entero")

def unidad_de_categorias(categorias,comida,higiene,snack,productos):
    total = 0
    categoria_may = categoria.lower()
    for codigo in producto:
        if producto[codigo][2].lower()== categoria_may:
            total = total + productos [codigo][1]
    print(f"No hay productos en ese rango de precio {categoria}:{total}")

def busqueda_de_precio(p_min,p_max):
    lista = []
    for codigo in producto:
        precio = producto [codigo][0]
        stock = producto[codigo][1]
        if precio >= p_min and precio <= p_max and stock >0:
            nombre = producto[codigo][0]
            lista.append(f"{nombre}{codigo}")
    lista.sort()
    if len(lista)>0:
        for stock in lista:
            print(item)            
    else:
        print("no hay prductos en ese rango de stock")

def actualizar_precio(codigo,nuevo_precio,productos,stock):
    codigo_may = codigo_may.upper()
    if buscar_codigo(codigo_may,stok) == True:
        stock[codigo_may][0]=nuevo_precio
        return True
    else:
        return False

def agregar_productos(codigo,nombre,categoria,marca,peso_kg,es_importado,es_para_cachorros,nuevo_precio,p_min,p_max,productos,stock):
    codigo_may = codigo_may.upper()
    if buscar_producto(codigo_may,productos)== True:
        return False
    productos[codigo_may]=[codigo,nombre,categoria,marca,peso,es_importado]
    stock[codigo_may]=[nuevo_precio,stock_disponibles]
    return True
def eliminar(codigo,producto,stock):
    codigo_may =codigo.upper()
    if buscar_codigo(codigo_may,producto)== True:
        del stock[codigo_may]
        del producto[codigo_may]
        return True
    else:
        return False
                     
    
    
                    


productos ={
    "m001": ["alimento Premium","comida","DogPlus",10,True,False],
    "m002": ["arena Aglomerante","higiene","catclean",8,False,False]
    "m003": ["snack dental","snack","BiteJoy",1,True,True],
    "m004":["shampoo suave","higene","PetCare",0.5,False,True]
    "m005":["Correa Nylon","accesorio","Walpro",0.3,True,False],
    "m006":["Cama Mediana","accesorio","CozyPet",2,False,False]
    }

    
stock = {
    "m001": [32990,12],
    "m002": [9990,0]
    "m003": [5490,25],
    "m004": [7990,5]
    "m005": [11990,7],
    "m006": [24990,3]
    }

while True:

    print("============= MENU PRINCIPAL=============")
    print("1.unidad por categoria")
    print("2.busqueda de producto por rango de precio")
    print("3.Actualizar precio del producto")
    print("4.agregar producto")
    print("5.eliminar producto")
    print("6.salir")
    print("==========================================")

    opcion = input("ingresa una opcion:")

    if opcion == 1:
        gategoria= input(ingrese categoria:
        stock_producto(codigo,producto,categoria)                 


    elif opcion == 2:
        while True:
            try:
                p_min=int(input("ingrese precio minimo:")
                p_max = int(input("ingrese precio maximo:")
                if p_min >=0 and p_max >=0 and p_min <= p_max:
                   break
                else:
                    print("debeingresar valores enteros mayor o igual a 0u p_min <= p_max")
            except:
                print("debe ingresar valores enteros")
        busqueda_precio(p_min,p_max,producto,stock)
        
        


    elif opcion == 3:
        while True:
            codigo = input("ingrese el codigo del producto")
            if buscar_precio(codigo,producto)== True:
                break
            else:
                print("el codigo no exixte")
        while True:
            try:
                nuevo_precio=int(input("ingrese el precio:"))
                if nuevo_precio >0:
                    break
                else:
                    print("el precio debe ser mayor a 0")
            except:
                print("debe ingresar un numero entero")
        if actualizar_precio(codigo,nuevo_precio,producto,stock)==True
            print("precio actualizado")
            resp=input("¿desea actualizar eñl precio s/n:?")
            while resp!="s" and resp!="n":
                resp = input("decea actualizar otro precio? s/n")
                if resp =="n":
                    continue



        

    elif opcion == 4:
        codigo=input("ingrese codigo")
        nombre=input("ingrese nombre")
        categoria=input("ingres la categoria")
        marca=input("ingrese la marca")
        peso=input("ingrese el precio")
        while True:
            try:
                
                        



        


    elif opcion == 5:
        codigo= input("ingrese el codigo del producto a eliminar:")
        if eliminar_producto(codigo,producto,stock)==True:
            print("producto eliminado")
        else:
            print("codigo no existe")


        


    elif opcion == 6:
        print("programa finalizado"
        break
    else:
        print("Debe seleccionar una opcion valida")
