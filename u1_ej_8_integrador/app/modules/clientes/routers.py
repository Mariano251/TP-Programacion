from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List, Optional
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])


# ---------------------------------------------------------
# ALTA DE CLIENTE
# Método: POST | Endpoint: /clientes | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.ClienteRead, status_code=status.HTTP_201_CREATED
)
def alta_cliente(cliente: schemas.ClienteCreate):
    return services.crear(cliente)


# ---------------------------------------------------------
# LISTAR CLIENTES con filtros avanzados
# Método: GET | Endpoint: /clientes | Estado: 200 OK
# Filtros: skip, limit, ciudad, solo_activos, con_deuda
# ---------------------------------------------------------
@router.get(
    "/", response_model=List[schemas.ClienteRead], status_code=status.HTTP_200_OK
)
def listar_clientes(
    skip: int = Query(0, ge=0, description="Cantidad de registros a omitir"),
    limit: int = Query(10, le=50, description="Máximo de registros a devolver"),
    ciudad: Optional[str] = Query(None, description="Filtrar por ciudad"),
    solo_activos: Optional[bool] = Query(None, description="Filtrar solo clientes activos"),
    con_deuda: Optional[bool] = Query(None, description="Filtrar por deuda pendiente"),
):
    return services.obtener_todos(skip, limit, ciudad, solo_activos, con_deuda)


# ---------------------------------------------------------
# DETALLE DE CLIENTE
# Método: GET | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
def detalle_cliente(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return cliente


# ---------------------------------------------------------
# ACTUALIZACIÓN TOTAL
# Método: PUT | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
def actualizar_cliente(cliente: schemas.ClienteCreate, id: int = Path(..., gt=0)):
    actualizado = services.actualizar_total(id, cliente)
    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return actualizado


# ---------------------------------------------------------
# BORRADO LÓGICO
# Método: PUT | Endpoint: /clientes/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}/desactivar",
    response_model=schemas.ClienteRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0)):
    desactivado = services.desactivar(id)
    if not desactivado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return desactivado


# ---------------------------------------------------------
# ESTADO DE CUENTA (Lógica de Negocio)
# Método: GET | Endpoint: /clientes/{id}/estado-cuenta | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}/estado-cuenta",
    response_model=schemas.ClienteEstadoCuentaResponse,
    status_code=status.HTTP_200_OK,
)
def estado_cuenta(id: int = Path(..., gt=0)):
    resultado = services.obtener_estado_cuenta(id)
    if not resultado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return resultado