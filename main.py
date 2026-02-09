from datamodel.pets_data import PetsDataList, DefaultResponse
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
import httpx
from typing import Union

# Create MCP server
mcp = FastMCP("Pet Adoption Information server")

BASE_URL = "https://huachitos.cl/api"

@mcp.tool()
async def list_all_pets() -> Union[PetsDataList, DefaultResponse]:
    """List all available pets for adoption."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/animales")
        if response.status_code == 404:
            data = response.json()
            return DefaultResponse.model_validate(data)
        response.raise_for_status()
        data = response.json()
        validated_data = PetsDataList.model_validate(data)
        return validated_data
    
# status can be "adopcion", "encontrado" or "perdido"
@mcp.tool()
async def get_pet_by_status(status: str) -> Union[PetsDataList, DefaultResponse]:
    """Get pets by their status (adopcion, encontrado, perdido)."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/animales/estado/{status}")
        if response.status_code == 404:
            data = response.json()
            return DefaultResponse.model_validate(data)
        response.raise_for_status()
        data = response.json()
        validated_data = PetsDataList.model_validate(data)
        return validated_data
    
# Get pets by region (e.g., "Metropolitana", "Valparaiso", etc.). Take a look a enumerated_regions 
# in datamodel/pets_data.py for the region_id to region name mapping.
@mcp.tool()
async def get_pet_by_region(region_id: int) -> Union[PetsDataList, DefaultResponse]:
    """Get pets by their region. Consider the following region_id to region name mapping:
        1: "Arica_y_Parinacota",
        2: "Tarapaca",
        3: "Antofagasta",
        4: "Atacama",
        5: "Coquimbo",
        6: "Valparaiso",
        7: "Metropolitana",
        8: "Libertador_Bernardo_O_Higgins",
        9: "Maule",
        10: "Nuble",
        11: "Biobio",
        12: "La_Araucania",
        13: "Los_Rios",
        14: "Los_Lagos",
        15: "Aysen",
        16: "Magallanes"
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/animales/region/{region_id}")
        if response.status_code == 404:
            data = response.json()
            return DefaultResponse.model_validate(data)
        response.raise_for_status()
        data = response.json()
        validated_data = PetsDataList.model_validate(data)
        return validated_data
    
# Get pets by type (e.g., "perro", "gato", etc.)
@mcp.tool()
async def get_pet_by_type(type: str) -> Union[PetsDataList, DefaultResponse]:
    """Get pets by their type (e.g., "perro", "gato", "conejo", "roedor", "ave")."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/animales/tipo/{type}")
        if response.status_code == 404:
            data = response.json()
            return DefaultResponse.model_validate(data)
        response.raise_for_status()
        data = response.json()
        validated_data = PetsDataList.model_validate(data)
        return validated_data
    
# Get pets by region, type and status. This is a more specific query that combines the previous filters.
@mcp.tool()
async def get_pet_by_region_type_status(region_id: int, type: str, status: str) -> Union[PetsDataList, DefaultResponse]:
    """Get pets by region, type and status.
        - type can be "perro", "gato", etc.
        - status can be "adopcion", "encontrado" or "perdido".
        - region_id to region name mapping:
            1: "Arica_y_Parinacota",
            2: "Tarapaca",
            3: "Antofagasta",
            4: "Atacama",
            5: "Coquimbo",
            6: "Valparaiso",
            7: "Metropolitana",
            8: "Libertador_Bernardo_O_Higgins",
            9: "Maule",
            10: "Nuble",
            11: "Biobio",
            12: "La_Araucania",
            13: "Los_Rios",
            14: "Los_Lagos",
            15: "Aysen",
            16: "Magallanes"
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/animales/region/{region_id}/tipo/{type}/estado/{status}")
        if response.status_code == 404:
            data = response.json()
            return DefaultResponse.model_validate(data)
        response.raise_for_status()
        data = response.json()
        validated_data = PetsDataList.model_validate(data)
        return validated_data
    
if __name__ == "__main__":
    mcp.run()