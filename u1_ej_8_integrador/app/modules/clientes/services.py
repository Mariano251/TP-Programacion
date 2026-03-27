from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead

# Datos iniciales en memoria (igual que categorias)
db_clientes: List[ClienteRead] = [
    ClienteRead(id=1, nombre="Ana García", email="ana@email.com", telefono="+5491112345678", ciudad="Buenos Aires", activo=True, saldo_deuda=0.0),
    ClienteRead(id=2, nombre="Carlos López", email="carlos@email.com", telefono="+5491187654321", ciudad="Córdoba", activo=True, saldo_deuda=2500.0),
    ClienteRead(id=3, nombre="María Torres", email="maria@email.com", telefono="+5491199887766", ciudad="Rosario", activo=False, saldo_deuda=0.0),
]
id_counter = 4


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_todos(
    skip: int = 0,
    limit: int = 10,
    ciudad: Optional[str] = None,
    solo_activos: Optional[bool] = None,
    con_deuda: Optional[bool] = None,
) -> List[ClienteRead]:
    resultado = db_clientes

    # Filtro por ciudad (case-insensitive)
    if ciudad:
        resultado = [c for c in resultado if c.ciudad.lower() == ciudad.lower()]

    # Filtro por estado activo
    if solo_activos is not None:
        resultado = [c for c in resultado if c.activo == solo_activos]

    # Filtro por deuda pendiente
    if con_deuda is not None:
        if con_deuda:
            resultado = [c for c in resultado if c.saldo_deuda > 0]
        else:
            resultado = [c for c in resultado if c.saldo_deuda == 0]

    return resultado[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None


def actualizar_total(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            actualizado = ClienteRead(id=id, **data.model_dump())
            db_clientes[index] = actualizado
            return actualizado
    return None


def desactivar(id: int) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            actualizado = ClienteRead(**c_dict)
            db_clientes[index] = actualizado
            return actualizado
    return None


def obtener_estado_cuenta(id: int) -> Optional[dict]:
    cliente = obtener_por_id(id)
    if not cliente:
        return None

    # Regla de negocio: determinar mensaje según saldo y estado
    tiene_deuda = cliente.saldo_deuda > 0
    if not cliente.activo:
        mensaje = "Cliente inactivo."
    elif tiene_deuda:
        mensaje = f"El cliente tiene una deuda pendiente de ${cliente.saldo_deuda:.2f}."
    else:
        mensaje = "El cliente está al día, sin deuda pendiente."

    return {
        "id": cliente.id,
        "nombre": cliente.nombre,
        "saldo_deuda": cliente.saldo_deuda,
        "tiene_deuda": tiene_deuda,
        "activo": cliente.activo,
        "mensaje": mensaje,
    }