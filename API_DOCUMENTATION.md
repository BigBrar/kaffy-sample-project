# Medical Store Management System - API Documentation

This document provides complete technical specifications for all backend API endpoints in the Medical Store Management System. This documentation is intended for frontend developers to implement a complete frontend application.

**Backend URL**: https://kaffy-sample-project.onrender.com

## Table of Contents
1. [Authentication](#authentication)
2. [Public Endpoints](#public-endpoints)
3. [Store Management](#store-management)
4. [Medicine Management](#medicine-management)
5. [Data Models](#data-models)
6. [Error Handling](#error-handling)

## Authentication

All authenticated endpoints require an Authorization header with the format:
`Authorization: Bearer {token}`

### Signup
**Endpoint**: `POST /api/auth/signup`
**Description**: Register a new store owner account
**Request Body**:
```json
{
  "name": "string",
  "email": "string",
  "password": "string",
  "licensenumber": "string"
}
```

**Response Success (201)**:
```json
{
  "message": "Store owner registered successfully"
}
```

**Response Error (400)**:
```json
{
  "message": "Missing required fields: {field1, field2, ...}"
}
```
OR
```json
{
  "message": "Invalid email address"
}
```
OR
```json
{
  "message": "Email already registered"
}
```

### Login
**Endpoint**: `POST /api/auth/login`
**Description**: Authenticate a store owner and receive a JWT token
**Request Body**:
```json
{
  "email": "string",
  "password": "string"
}
```

**Response Success (200)**:
```json
{
  "token": "string" // JWT token for authenticated requests
}
```

**Response Error (400)**:
```json
{
  "message": "Missing required fields: email, password"
}
```

**Response Error (401)**:
```json
{
  "message": "Invalid email or password"
}
```

## Public Endpoints

### Search Medicine
**Endpoint**: `GET /api/users/search_medicine`
**Description**: Search for a medicine and get the nearest stores that have it in stock
**Query Parameters**:
- `medicine_name` (string): Name of the medicine to search for
- `lat` (float): User's latitude
- `lon` (float): User's longitude

**Example Request**:
```
GET /api/users/search_medicine?medicine_name=Paracetamol&lat=30.9009&lon=75.8572
```

**Response Success (200)**:
```json
[
  {
    "store_id": "string",
    "store_name": "string",
    "store_location": {
      "lat": "float",
      "long": "float",
      "location_metadata": ["string"]
    },
    "medicine_name": "string",
    "medicine_price": "float",
    "medicine_stock": "integer",
    "distance_km": "float"
  }
]
```

**Response Error (400)**:
```json
{
  "error": "Missing required query parameters: medicine_name, lat, lon"
}
```

**Response Error (404)**:
```json
{
  "message": "No stores found with {medicine_name} in stock near your location."
}
```

### Nearest Stores
**Endpoint**: `GET /api/users/nearest_stores`
**Description**: Get the nearest medical stores to the given location (regardless of medicine)
**Query Parameters**:
- `lat` (float): User's latitude
- `lon` (float): User's longitude

**Example Request**:
```
GET /api/users/nearest_stores?lat=30.9009&lon=75.8572
```

**Response Success (200)**:
```json
[
  {
    "store_id": "string",
    "store_name": "string",
    "store_location": {
      "lat": "float",
      "long": "float",
      "location_metadata": ["string"]
    },
    "distance_km": "float"
  }
]
```

**Response Error (400)**:
```json
{
  "error": "Missing required query parameters: lat, lon"
}
```

### Stores Within Radius
**Endpoint**: `GET /api/users/stores_within_radius`
**Description**: Get medical stores within a specified radius from the given location
**Query Parameters**:
- `lat` (float): User's latitude
- `lon` (float): User's longitude
- `radius_km` (float, optional): Maximum distance in kilometers (defaults to 10km)

**Example Requests**:
```
GET /api/users/stores_within_radius?lat=30.9009&lon=75.8572&radius_km=25
GET /api/users/stores_within_radius?lat=30.9009&lon=75.8572
```

**Response Success (200)**:
```json
[
  {
    "store_id": "string",
    "store_name": "string",
    "store_location": {
      "lat": "float",
      "long": "float",
      "location_metadata": ["string"]
    },
    "distance_km": "float"
  }
]
```

**Response Error (400)**:
```json
{
  "error": "Missing required query parameters: lat, lon"
}
```

### Store Details
**Endpoint**: `GET /api/users/store_details/{store_id}`
**Description**: Get detailed information about a specific store including its inventory
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
GET /api/users/store_details/abf8e394-5862-4118-a09a-3b539387c9cf
```

**Response Success (200)**:
```json
{
  "id": "string",
  "name": "string",
  "lat": "float",
  "long": "float",
  "location_metadata": ["string"],
  "owner_id": "string",
  "inventory": [
    {
      "id": "string",
      "name": "string",
      "manufacturer": "string",
      "price": "float",
      "stock": "integer"
    }
  ]
}
```

**Response Error (404)**:
```json
{
  "message": "Store not found"
}
```

## Store Management

### Get All Stores
**Endpoint**: `GET /api/stores/`
**Description**: Get all stores owned by the logged-in user
**Example Request**:
```
GET /api/stores/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
[
  {
    "id": "string",
    "name": "string",
    "lat": "float",
    "long": "float",
    "location_metadata": ["string"],
    "owner_id": "string"
  }
]
```

### Get Specific Store
**Endpoint**: `GET /api/stores/{store_id}`
**Description**: Get a specific store by its ID
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
GET /api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
{
  "id": "string",
  "name": "string",
  "lat": "float",
  "long": "float",
  "location_metadata": ["string"],
  "owner_id": "string"
}
```

**Response Error (404)**:
```json
{
  "message": "Store not found or access denied"
}
```

### Create Store
**Endpoint**: `POST /api/stores/`
**Description**: Create a new store for the logged-in user
**Request Body**:
```json
{
  "name": "string",
  "lat": "float",
  "long": "float",
  "location_metadata": ["string"]
}
```

**Example Request**:
```
POST /api/stores/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "name": "My Medical Store",
  "lat": 30.9009,
  "long": 75.8572,
  "location_metadata": ["City Name", "State", "Country"]
}
```

**Response Success (201)**:
```json
{
  "message": "Store created successfully",
  "store": {
    "id": "string",
    "name": "string",
    "lat": "float",
    "long": "float",
    "location_metadata": ["string"],
    "owner_id": "string"
  }
}
```

**Response Error (400)**:
```json
{
  "message": "Missing required fields: name, lat, long, location_metadata"
}
```

### Update Store
**Endpoint**: `PUT /api/stores/{store_id}`
**Description**: Update an existing store
**Path Parameter**:
- `store_id` (string): ID of the store
**Request Body**:
```json
{
  "name": "string", // Optional
  "lat": "float", // Optional
  "long": "float", // Optional
  "location_metadata": ["string"] // Optional
}
```

**Example Request**:
```
PUT /api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "name": "Updated Store Name"
}
```

**Response Success (200)**:
```json
{
  "message": "Store updated successfully"
}
```

**Response Error (404)**:
```json
{
  "message": "Store not found or access denied"
}
```

### Delete Store
**Endpoint**: `DELETE /api/stores/{store_id}`
**Description**: Delete a store and its associated inventory
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
DELETE /api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
{
  "message": "Store and associated inventory deleted successfully"
}
```

**Response Error (404)**:
```json
{
  "message": "Store not found or access denied"
}
```

## Medicine Management

### Get All Medicines
**Endpoint**: `GET /api/medicines/`
**Description**: Get all medicines in the logged-in user's store inventory
**Query Parameters (optional)**:
- `store_id`: string - Filter medicines by specific store ID

**Note**: If `store_id` is not provided, returns medicines from all stores owned by the authenticated user. If `store_id` is provided, validates that the user owns the specified store before returning its medicines.

**Example Request** (Get all medicines from all stores):
```
GET /api/medicines/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Example Request** (Get medicines from specific store):
```
GET /api/medicines/?store_id=abf8e394-5862-4118-a09a-3b539387c9cf
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
[
  {
    "id": "string",
    "name": "string",
    "manufacturer": "string",
    "price": "float",
    "stock": "integer"
  }
]
```

### Get Specific Medicine
**Endpoint**: `GET /api/medicines/{medicine_id}`
**Description**: Get a specific medicine by its ID
**Path Parameter**:
- `medicine_id` (string): ID of the medicine

**Example Request**:
```
GET /api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
{
  "id": "string",
  "name": "string",
  "manufacturer": "string",
  "price": "float",
  "stock": "integer"
}
```

**Response Error (404)**:
```json
{
  "message": "Medicine not found"
}
```

### Create Medicine
**Endpoint**: `POST /api/medicines/`
**Description**: Create a new medicine in a specific store's inventory
**Request Body**:
```json
{
  "name": "string",
  "manufacturer": "string",
  "price": "float",
  "stock": "integer",
  "store_id": "string (optional) - ID of the store this medicine belongs to"
}
```

**Important Note**: Store owners with multiple stores must specify the `store_id` parameter to indicate which store the medicine belongs to. If omitted, the medicine will be associated with the authenticated user's context (backward compatibility).

**Example Request**:
```
POST /api/medicines/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "name": "Paracetamol",
  "manufacturer": "ABC Pharmaceuticals",
  "price": 15.50,
  "stock": 100,
  "store_id": "abf8e394-5862-4118-a09a-3b539387c9cf"
}
```

**Response Success (201)**:
```json
{
  "message": "Medicine created successfully"
}
```

**Response Error (400)**:
```json
{
  "message": "Missing required fields: name, manufacturer, price, stock"
}
```

**Response Error (403)**:
```json
{
  "message": "Access denied. You don't own this store."
}
```

**Response Error (404)**:
```json
{
  "message": "Store not found"
}
```

### Update Medicine
**Endpoint**: `PUT /api/medicines/{medicine_id}`
**Description**: Update an existing medicine in a specific store
**Path Parameter**:
- `medicine_id` (string): ID of the medicine
**Request Body**:
```json
{
  "name": "string", // Optional
  "manufacturer": "string", // Optional
  "price": "float", // Optional
  "stock": "integer", // Optional
  "store_id": "string (optional) - ID of the store this medicine belongs to"
}
```

**Important Note**: Store owners with multiple stores can specify the `store_id` parameter to indicate which store the medicine belongs to. If omitted, the medicine will be associated with the authenticated user's context (backward compatibility).

**Example Request**:
```
PUT /api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "price": 20.00,
  "stock": 50,
  "store_id": "abf8e394-5862-4118-a09a-3b539387c9cf"
}
```

**Response Success (200)**:
```json
{
  "message": "Medicine updated successfully"
}
```

**Response Error (404)**:
```json
{
  "message": "Medicine not found"
}
```

**Response Error (403)**:
```json
{
  "message": "Access denied. You don't own this store."
}
```

### Delete Medicine
**Endpoint**: `DELETE /api/medicines/{medicine_id}`
**Description**: Delete a medicine from the inventory
**Path Parameter**:
- `medicine_id` (string): ID of the medicine

**Example Request**:
```
DELETE /api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response Success (200)**:
```json
{
  "message": "Medicine deleted successfully"
}
```

**Response Error (404)**:
```json
{
  "message": "Medicine not found"
}
```

## Data Models

### Store Owner (StoreOwner)
```json
{
  "id": "string (UUID)",
  "name": "string",
  "email": "string",
  "licensenumber": "string"
}
```

### Store
```json
{
  "id": "string (UUID)",
  "name": "string",
  "lat": "float (latitude)",
  "long": "float (longitude)",
  "location_metadata": "array of strings (location details like city, state, etc.)",
  "owner_id": "string (UUID of the store owner)"
}
```

### Medicine
```json
{
  "id": "string (UUID)",
  "name": "string",
  "manufacturer": "string",
  "price": "float",
  "stock": "integer"
}
```

## Error Handling

The frontend should handle various HTTP status codes:
- **200**: Success
- **201**: Created
- **400**: Bad Request (missing/invalid data)
- **401**: Unauthorized (missing/invalid/expired token)
- **403**: Forbidden (access denied)
- **404**: Not Found
- **500**: Internal Server Error

## Implementation Notes

1. Store owners must create a store before adding medicines to inventory
2. Medicines are associated with specific stores
3. When a store is deleted, all associated medicines are automatically removed
4. The search functionality only returns medicines with stock > 0
5. Distance calculations use the Haversine formula for accuracy
6. All POST and PUT requests require Content-Type: application/json header
7. Authentication tokens should be stored securely (e.g., in localStorage or sessionStorage)
8. All authenticated requests must include the Authorization header with the Bearer token
9. Store owners with multiple stores must specify the `store_id` parameter when creating or updating medicines
10. The `store_id` parameter is optional for backward compatibility but recommended for multi-store owners