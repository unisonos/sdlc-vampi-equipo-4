# Matriz de riesgos

Una fila por riesgo. La columna «Caso de abuso» cita los issues con #n. El checkpoint lee solo esta tabla: no agregue otras tablas a este archivo.

| ID | Amenaza | STRIDE | Caso de abuso | Probabilidad | Impacto | Riesgo | Tratamiento |
|:---|:---|:---|:---|:---|:---|:---|:---|
| R-01 | El motor de regex recibe un correo que lo deja trabajando indefinidamente / por mucho tiempo, consumiendo el CPU. | D | #3 | 1 | 3 | 3 | Mitigar |
| R-02 | Inyección SQL en el parámetro {book_title} en la peticón de libros. | T | #4 | 3 | 3 | 9 |  |
| R-03 | Usuario anónimo consigue información de todos los usuarios de la aplicación sin ser registrado. | R | #5 | 2 | 2 | 4 |  |
| R-04 | Un usuario se declara a sí mismo como administrador al crear la cuenta. | S | #6 | 2 | 3 | 6 |  |
| R-05 | Un usuario cambia la contraseña de un usuario administrador para conseguir acceso a su cuenta. | E | #7 | 2 | 3 | 6 |  |
| R-06 | Un usuario consigue una lista de todos los usuarios de la plataforma. | I | #8 | 2 | 2 | 4 |  |


## Escala

Probabilidad (P):

- **1, baja.** Requiere acceso privilegiado, conocimiento interno o una cadena de varios pasos.
- **2, media.** Un usuario registrado lo logra con herramientas comunes.
- **3, alta.** Cualquier visitante anónimo lo logra desde el navegador.

Impacto (I):

- **1, bajo.** Afecta a un usuario y se revierte sin pérdida.
- **2, medio.** Expone o altera datos de varios usuarios, o detiene una función.
- **3, alto.** Expone datos sensibles en masa, da control de administración o detiene la app.

Riesgo = P × I. De 1 a 2 es bajo, de 3 a 4 es medio y de 6 a 9 es alto.

Tratamiento: **mitigar** (con el requerimiento #n que lo cubre), **aceptar** (con justificación), **transferir** o **evitar**.

## Mapa de calor

Escriba los ID de riesgo en la celda que les corresponde.

```
            Impacto 1     Impacto 2     Impacto 3
P 3      |             |             |             |
P 2      |             |             |             |
P 1      |             |             |             |
```
