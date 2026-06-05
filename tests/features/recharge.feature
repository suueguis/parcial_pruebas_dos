# language: es
Característica: Calculo del valor final de recargas de celular
  Como usuario del sistema RecargaYa S.A.S.
  Quiero calcular el valor final de mi recarga
  Para conocer el total de datos que recibire

  Escenario: Rechazo de recarga con monto menor al minimo permitido
    Dado que el monto de recarga es 500
    Y el usuario tiene plan estandar
    Cuando calculo el valor final de la recarga
    Entonces la recarga debe ser rechazada

  Escenario: Rechazo de recarga con monto mayor al maximo permitido
    Dado que el monto de recarga es 75000
    Y el usuario tiene plan estandar
    Cuando calculo el valor final de la recarga
    Entonces la recarga debe ser rechazada

  Escenario: Recarga valida sin bonificacion para usuario estandar
    Dado que el monto de recarga es 5000
    Y el usuario tiene plan estandar
    Cuando calculo el valor final de la recarga
    Entonces el porcentaje de bonificacion total es 0
    Y el valor final es 5000

  Escenario: Recarga con bonificacion del 10 porciento para usuario estandar
    Dado que el monto de recarga es 10000
    Y el usuario tiene plan estandar
    Cuando calculo el valor final de la recarga
    Entonces el porcentaje de bonificacion total es 10
    Y el valor final es 11000

  Escenario: Usuario premium obtiene bonificacion adicional del 5 porciento
    Dado que el monto de recarga es 10000
    Y el usuario tiene plan premium
    Cuando calculo el valor final de la recarga
    Entonces el porcentaje de bonificacion total es 15
    Y el valor final es 11500

  Esquema del escenario: Verificacion de bonificaciones segun monto y tipo de usuario
    Dado que el monto de recarga es <monto>
    Y el usuario tiene plan <tipo_usuario>
    Cuando calculo el valor final de la recarga
    Entonces el porcentaje de bonificacion total es <bonificacion>
    Y el valor final es <valor_final>

    Ejemplos:
      | monto | tipo_usuario | bonificacion | valor_final |
      | 1000  | estandar     | 0            | 1000        |
      | 10000 | estandar     | 10           | 11000       |
      | 30000 | estandar     | 25           | 37500       |
      | 10000 | premium      | 15           | 11500       |
      | 30000 | premium      | 30           | 39000       |
      | 50000 | premium      | 30           | 65000       |
