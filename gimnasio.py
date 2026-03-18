"""2. Gimnasio: acceso por edad
Un gimnasio ofrece clases según la edad:
 menor de 13 → no puede ingresar
 de 13 a 17 → clase juvenil
 de 18 a 59 → clase general
 60 o más → clase senior
Pide la edad de una persona y muestra a qué grupo pertenece.
Practica: if, elif, else."""




edad = int(input("Bienvenido al Gimnasio FITWEARE. Elija su rango de su edad: /1.Menor de 13 años/ 2.Edades de 13 años a 17 años /3.Edades de 18 años a 59 años /4.Edades de 60 años o mas./"))
if edad == 1:
    print("No puede ingresar,Yaper de Jesus")
elif edad == 2:
    print("Usted es clase juvenil")
elif edad == 3:
    print("Usted es clase general")
elif edad == 4:
    print("Usted es clase senior")
