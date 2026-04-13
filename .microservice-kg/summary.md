# Microservice KG Summary

- Generated at: 2026-04-13T08:22:48.914Z
- Input directory: /Users/adith.jose.ext/Desktop/untitled folder 4/workspace/AJ58282__fast-api-ecom
- Services discovered: 1
- Service edges discovered: 0

## Service Graph

```mermaid
graph LR
```

## HTTP endpoint map

Per-service routes (useful when the service graph above has no edges).

```mermaid
flowchart TB
  subgraph G_AJ58282__fast_api_ecom["AJ58282__fast-api-ecom"]
    direction LR
    H_AJ58282__fast_api_ecom["API"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_0["GET /"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_1["GET /products"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_2["GET /products/{}"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_3["POST /products"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_4["DELETE /products/{}"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_5["PUT /products/{}"]
  end
```

## Services

### AJ58282__fast-api-ecom
- Language: python
- Framework: fastapi
- Root: .
- Endpoints: 6
- Clients: 0
- Method interactions: 0

## Edge Evidence



## HTTP endpoint map

Per-service routes (useful when the service graph above has no edges).

```mermaid
flowchart TB
  subgraph G_AJ58282__fast_api_ecom["AJ58282__fast-api-ecom"]
    direction LR
    H_AJ58282__fast_api_ecom["API"]
    H_AJ58282__fast_api_ecom --> E_AJ58282__fast_api_ecom_6["GET /users/20"]
  end
```