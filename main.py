from ast import Break
from functions import eliminar_usuario_por_id

optionsMenu = 150
employeds= [] 
print("--------Registro Empleado--------")
while optionsMenu !=0:

    print("1/ Registrar un empleado")
    print("2/ ver todos los empleados")
    print("3/ Ver el total de Nomina")
    print("4/ Eliminar empleado por id")
    print("0/ Terminar procesos")
    optionsMenu=int(input("  ---Digita una opcióm:   ---"))
    if optionsMenu == 0:
        print("terminando procesos, gracias por su actividad")
        Break
    elif optionsMenu == 1:
        employed = {}
        print(" ingrese los datos del empleado a registrar:   ")
        employed["id"]=input("dijite el id del empleado a registrar:   ")
        employed["nombre"]=input("dijite el nombre del empleado:  ")
        employed["correo"]=input("ingrese el correo del empleado ")
        employed["cargo"]=input(" dijite el cargo del empleado:   ")
        employed["telefono"]=input("ingrese el numero de telefono del empleado:   ")
        employed["valorHora"]=float(input(" dijite el valor que gana el empleado por hora:   "))
        employed["numeroHoras"]=float(input("dijite las horas trabajadas al mes del empleado:   "))
        employeds.append(employed)
        print("empelado agregado con exito aggregado con exito \n")
    elif optionsMenu == 2:
        if employeds:
            print(" empleados  registrados")
            for employedSelected in employeds:
                operationSalary = employedSelected["valorHora"] *employedSelected["numeroHoras"]
                employedSelected["salario"] = operationSalary
                print (f"nombre: {employedSelected["nombre"]}")
                print (f"cargo: {employedSelected["cargo"]}")
                print (f"salario: ${employedSelected["salario"]}")
        else:("no se encuentra ningun usuario registrado ")
    elif optionsMenu == 3: 
        print(" ver el total nomina acumulado de los empleados")
        total_nomina = 0
        for employedSelected in employeds:
            operationSalary = employedSelected["valorHora"] *employedSelected["numeroHoras"]
            employedSelected["salario"]= operationSalary
            total_nomina += employedSelected ["salario"]
        print(f"el total de nomina es {total_nomina}")
    elif optionsMenu == 4:
        print(" elimina un empleado")
        id_search = int(input("ingresa el id del usuario a eliminar :  "))
        if eliminar_usuario_por_id(employeds, id_search):
            print("eliminadoooo")


 

