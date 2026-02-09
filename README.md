# Pet Adoption Information MCP Server

A Model Context Protocol (MCP) server that provides access to pet adoption information from the Huachitos.cl API. This server allows users to query and retrieve data about pets available for adoption, lost pets, and found pets across different regions in Chile.

## Features

- **List All Pets**: Retrieve all available pets for adoption
- **Filter by Status**: Get pets by their status (adoption, found, lost)
- **Filter by Region**: Query pets from specific Chilean regions using region IDs
- **Filter by Type**: Search pets by animal type (dog, cat, rabbit, rodent, bird)
- **Combined Filters**: Advanced queries combining region, type, and status
- **Error Handling**: Graceful handling of 404 responses with informative messages

## Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package installer)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or if using the project structure:

```bash
pip install .
```

## Usage

### Running the Server

```bash
python main.py
```

The MCP server will start and listen for incoming requests.

### Available Tools

The server provides the following MCP tools:

#### 1. `list_all_pets`
Lists all available pets for adoption.

**Returns**: `PetsDataList` or `DefaultResponse` (on 404)

#### 2. `get_pet_by_status`
Get pets by their status.

**Parameters**:
- `status`: String - One of "adopcion", "encontrado", or "perdido"

**Returns**: `PetsDataList` or `DefaultResponse` (on 404)

#### 3. `get_pet_by_region`
Get pets by their region using region IDs.

**Parameters**:
- `region_id`: Integer - Region identifier (1-16)

**Region Mapping**:
- 1: Arica y Parinacota
- 2: Tarapacá
- 3: Antofagasta
- 4: Atacama
- 5: Coquimbo
- 6: Valparaíso
- 7: Metropolitana
- 8: Libertador Bernardo O'Higgins
- 9: Maule
- 10: Ñuble
- 11: Biobío
- 12: La Araucanía
- 13: Los Ríos
- 14: Los Lagos
- 15: Aysén
- 16: Magallanes

**Returns**: `PetsDataList` or `DefaultResponse` (on 404)

#### 4. `get_pet_by_type`
Get pets by their type.

**Parameters**:
- `type`: String - Animal type (e.g., "perro", "gato", "conejo", "roedor", "ave")

**Returns**: `PetsDataList` or `DefaultResponse` (on 404)

#### 5. `get_pet_by_region_type_status`
Advanced query combining region, type, and status filters.

**Parameters**:
- `region_id`: Integer - Region identifier (1-16)
- `type`: String - Animal type
- `status`: String - Status ("adopcion", "encontrado", or "perdido")

**Returns**: `PetsDataList` or `DefaultResponse` (on 404)

## Data Models

### PetsData
Represents individual pet information:

```python
{
    "id": int,
    "nombre": str,
    "tipo": str,
    "color": str,
    "edad": str,
    "genero": str,
    "desc_fisica": str,
    "desc_personalidad": str,
    "desc_adicional": str,
    "esterilizado": int,
    "vacunas": int,
    "imagen": str,
    "equipo": str,
    "region": str,
    "comuna": str,
    "url": str
}
```

### PetsDataList
Container for a list of pets:

```python
{
    "data": [PetsData, ...]
}
```

### DefaultResponse
Error response model:

```python
{
    "message": str
}
```

## Error Handling

The server handles HTTP 404 responses gracefully by returning a `DefaultResponse` with an appropriate message instead of raising exceptions. This ensures that queries for non-existent data (e.g., invalid region IDs or types) return informative responses rather than causing the server to crash.

## API Source

This server queries the Huachitos.cl API (https://huachitos.cl/api) for pet adoption data. All data is sourced from this external API.

## Project Structure

```
pet_adoption_mcp/
├── main.py                 # Main MCP server implementation
├── pyproject.toml          # Project configuration
├── README.md              # This file
└── datamodel/
    ├── pets_data.py       # Pydantic data models
    └── __pycache__/       # Python cache files
```

## Dependencies

- `mcp>=1.0.0`: Model Context Protocol library
- `httpx>=0.27.0`: HTTP client for async requests
- `pydantic`: Data validation (included with MCP)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source. Please check the license file for details.

## Support

For issues or questions, please open an issue in the GitHub repository.
