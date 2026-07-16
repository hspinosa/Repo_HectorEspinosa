                    #|nombre             |categoria |marca   |peso_kg |importado |es para cachcorro
productos = {'M001':['Alimentos Premium', 'comida', 'DogPlus', 10, True, False],
             'M002':['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
             'M003':['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
             'M004':['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
             'M005':['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
             'M006':['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
             }
        #       precio | unidades
stock = {'M001':[32990, 12],
         'M002':[9990, 0],
         'M003':[5490, 25],
         'M004':[7990, 5],
         'M005':[11990, 7],
         'M006':[24990, 3]
         }
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         

def menu_principal ():
    print ("1-Unidades por categoria")
    print ("2-Busqueda de productos por rango de precio")
    print ("3-Actualizar precio de producto")
    print ("4-Agregar producto")
    print ("5-Eliminar Producto")
    print ("6-Salir")
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         

def leer_Opcion():
    while True:
        try:
            menu = int(input("Ingrese un numero entre 1 al 6: "))
            if menu <= 0 or menu >= 7:
                print ("Ingrese un numero de menu valido")
                menu_principal()
            else:
                return menu
        except ValueError:
            print ("Ingrese un numero valido")
            menu_principal()
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         

def Unidad_Categoria(productos,stock):
    cantidades_de_categoria = 0
    codigo = input("Ingrese un codigo a buscar: ")
    for clave, categoria in productos.items():
        if categoria[1].upper() == codigo.upper():
            cantidades_de_categoria = cantidades_de_categoria + stock[clave][1]
    if cantidades_de_categoria <= 0:
        print ("El total encontrado es 0, no existe la categoria")
    else:
        print (f'El total de unidades disponible es {cantidades_de_categoria}')
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         

def busqueda_precio(productos,stock,p_min,p_max):
    lista_a_mostrar = []
    for clave, precio in stock.items():
        if precio[0] >= p_min and precio[0] <= p_max and precio[1] != 0 :
            Nombre_productoLista = productos[clave][0]
            Codigo_productoLista = clave
            lista_a_mostrar.append(f"{Nombre_productoLista} -- {Codigo_productoLista}")
    if len(lista_a_mostrar) <= 0:
        print ("No hay productos en ese rango de precios")
    else:
        lista_a_mostrar.sort()
        print (f"Los productos encontrados son {lista_a_mostrar}")
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         
def buscar_codigo(codigo,stock):
    for clave in stock:
        if clave.upper() == codigo.upper():
            return True
    return False


#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         
def actualizar_precio (codigo,nuevo_precio,stock):
    encontrado = buscar_codigo(codigo,stock)
    if encontrado == True:
        for clave in stock:
            if clave.upper() == codigo.upper():
                clave_a_actualizar = clave
        stock[clave_a_actualizar][0] = nuevo_precio
    return encontrado


#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         

def eliminar_producto(stock,productos,codigo):
    encontrado_para_eliminar = buscar_codigo(codigo,stock)
    if encontrado_para_eliminar == True:
        for clave in stock:
            if clave.upper() == codigo.upper():
                clave_a_eliminar = clave
        stock.pop(clave_a_eliminar)
        productos.pop(clave_a_eliminar)
    return encontrado_para_eliminar
#??????????????????????????????????????????????????????????????????????????????????????????????????????????????????         
#|nombre             |categoria |marca   |peso_kg |importado |es para cachcorro
def agregar_producto(stock,productos,codigo,nombre,categoria,marca,peso_kg,es_importado,es_para_cachorro, precio, unidades):
    for clave in stock:
        if clave.upper == codigo.upper:
            return False
    productos[codigo]:{nombre,categoria,marca,peso_kg,es_importado,es_para_cachorro}
    stock[codigo]:{precio,unidades}
    return True
def Validar_codigo_a_agregar(variable):
    codigo_a_validar = input(f'Ingrese el {variable} a agregar: ')
    codigo_validando = codigo_a_validar.strip()
    if len(codigo_validando) == 0:
        return False
    else:
        return codigo_a_validar

def validar_numero_a_agregar():
    try:
        numero_a_validar = float(input("Ingrese el peso a ingresar"))
        if numero_a_validar <= 0:
            return False
        else:
            return numero_a_validar
    except ValueError:
        return False

def Validar_precio_a_agregar(mensaje):
    try:
        precio_a_validar = int(input(mensaje))
        if precio_a_validar <= 0:
            return False
        else:
            return precio_a_validar
    except ValueError:
        return False
    
def validar_S_o_N(mensaje):
    sino_a_validar = input(mensaje)
    if sino_a_validar == 'S':
        return True
    elif sino_a_validar == 'N':
        return False
    else:
        return 'F'
    
#?????????????????????????????????????????????????????????????????????????????????????????????????????????????????? 
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////          
    
print ("========== Menú Principal ==========")
while True:
    menu_principal()
    menu_valido = leer_Opcion()
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////          
    if menu_valido == 1:
        Unidad_Categoria(productos,stock)
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////      
    if menu_valido == 2:
        while True:      
            while True:
#----------------------------------------------------------------------------------------------------------------
                try:
                    Numero_rango_Superior = float(input("Ingrese el rango superior de su busqueda: "))
                    if Numero_rango_Superior < 0:
                        print("Ingrese un numero superior a 0")
                    else:
                        break
                except ValueError:
                    print ("Debe de ingresar valores enteros")
#----------------------------------------------------------------------------------------------------------------
                    
            while True:
                try:
                    Numero_rango_inferior = float(input("Ingrese el rango inferior de su busqueda: "))
                    if Numero_rango_inferior < 0:
                        print ("Ingrese un numero inferior a 0")
                    else:
                        break
                except ValueError:
                    print ("Debe de ingresar valores enteros")
#----------------------------------------------------------------------------------------------------------------
            if Numero_rango_inferior >= Numero_rango_Superior:
                print ("rango inferior es mayor que rango superior")
            else:
                break
#----------------------------------------------------------------------------------------------------------------
        busqueda_precio(productos,stock,Numero_rango_inferior,Numero_rango_Superior)
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////      
    if menu_valido == 3:
        while True:
            codigo = input("Ingrese el codigo a buscar: ")
            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio <= 0:
                        print ("Ingrese un numero mayor a 0")
                    else:
                        break
                except ValueError:
                    print ("Ingrese un numero entero ")
        
            actualizado = actualizar_precio(codigo,nuevo_precio,stock)
            if actualizado == True:
                print ("Precio Actualizado")
            else:
                print ("El codigo no existe")
            continuar = input ("¿Desea actualizar otro precio (S/N)?")
            if continuar.upper() == 'N':
                break
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////      

    if menu_valido == 4:
        codigo_a_agregar = Validar_codigo_a_agregar('codigo')
        nombre_a_agregar = Validar_codigo_a_agregar('nombre')
        categoria_a_agregar = Validar_codigo_a_agregar('categoria')
        marca_a_agregar = Validar_codigo_a_agregar('marca')
        numero_a_agregar = validar_numero_a_agregar()
        es_importado_a_agregar = validar_S_o_N('¿El producto es importado? (S/N): ')
        es_para_cachorro_a_agregar = validar_S_o_N('¿El producto es para cachorro? (S/N): ')
        precio_a_agregar = Validar_precio_a_agregar('Ingrese el precio del producto: ')
        unidades_a_agregar = Validar_precio_a_agregar('Ingrese las unidades del producto: ')
        if codigo_a_agregar == False or nombre_a_agregar == False or categoria_a_agregar == False or marca_a_agregar == False or numero_a_agregar == False or es_importado_a_agregar == 'F' or es_para_cachorro_a_agregar == 'F' or precio_a_agregar == False or unidades_a_agregar == False:
            print ("Ocurrieron erroes de carga")
        else:
            agregado = agregar_producto(stock,productos,codigo_a_agregar,nombre_a_agregar,categoria_a_agregar,marca_a_agregar,numero_a_agregar,es_importado_a_agregar,es_para_cachorro_a_agregar, precio_a_agregar, unidades_a_agregar)
            if agregado == True:
                print ('Producto Agregado')
            else:
                print ('Producto Duplicado')
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////      

    if menu_valido == 5:
        codigo = input('ingrese el codigo a eliminar: ')
        eliminado = eliminar_producto(stock,productos,codigo)
        if eliminado == True:
            print ("Producto eliminado")
        else:
            print ("El codigo no existe")
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////      

    if menu_valido == 6:
        break

print ("Programa finalizado.")
