# Medical Store Management System - Frontend Integration Guide

This document provides complete information about the backend API for the Medical Store Management System. The frontend AI can use this guide to understand all endpoints and implement a complete frontend application.

**Backend URL**: https://kaffy-sample-project.onrender.com

## Project Overview

The Medical Store Management System is a Flask-based backend that enables:
1. Store owners to register, login, and manage their medicine inventory
2. Users to search for medicines and find the nearest stores that carry them
3. Location-based services using latitude/longitude coordinates

## Tech Stack Information

- Backend Framework: Flask (Python)
- Authentication: JWT tokens
- Database: JSON files (temporary storage)
- CORS: Enabled for frontend integration
- Location Calculations: Haversine formula for distance calculations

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

## Public Endpoints (No Authentication Required)

### 1. Medicine Search
**Endpoint**: `GET /api/users/search_medicine`
**Description**: Search for a medicine and get the nearest stores that have it in stock
**Query Parameters**:
- `medicine_name` (string): Name of the medicine to search for
- [lat](file://d:\kaffy_project_3\app\models\store_model.py#L10-L10) (float): User's latitude
- `lon` (float): User's longitude

**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/users/search_medicine?medicine_name=Paracetamol&lat=30.9009&lon=75.8572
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

### 2. Nearest Stores
**Endpoint**: `GET /api/users/nearest_stores`
**Description**: Get the nearest medical stores to the given location (regardless of medicine)
**Query Parameters**:
- [lat](file://d:\kaffy_project_3\app\models\store_model.py#L10-L10) (float): User's latitude
- `lon` (float): User's longitude

**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/users/nearest_stores?lat=30.9009&lon=75.8572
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

### 3. Stores Within Radius
**Endpoint**: `GET /api/users/stores_within_radius`
**Description**: Get medical stores within a specified radius from the given location
**Query Parameters**:
- [lat](file://d:\kaffy_project_3\app\models\store_model.py#L10-L10) (float): User's latitude
- `lon` (float): User's longitude
- `radius_km` (float, optional): Maximum distance in kilometers (defaults to 10km)

**Example Requests**:
```
GET https://kaffy-sample-project.onrender.com/api/users/stores_within_radius?lat=30.9009&lon=75.8572&radius_km=25
GET https://kaffy-sample-project.onrender.com/api/users/stores_within_radius?lat=30.9009&lon=75.8572&radius_km=30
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

### 4. Store Details
**Endpoint**: `GET /api/users/store_details/{store_id}`
**Description**: Get detailed information about a specific store including its inventory
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/users/store_details/abf8e394-5862-4118-a09a-3b539387c9cf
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

## Authentication Endpoints

### 1. Signup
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

**Example Request**:
```
POST https://kaffy-sample-project.onrender.com/api/auth/signup
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "licensenumber": "ABC123XYZ"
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

### 2. Login
**Endpoint**: `POST /api/auth/login`
**Description**: Authenticate a store owner and receive a JWT token
**Request Body**:
```json
{
  "email": "string",
  "password": "string"
}
```

**Example Request**:
```
POST https://kaffy-sample-project.onrender.com/api/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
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

## Authenticated Endpoints (Require JWT Token)

All authenticated endpoints require an Authorization header with the format:
`Authorization: Bearer {token}`

### Store Management

#### 1. Get All Stores
**Endpoint**: `GET /api/stores/`
**Description**: Get all stores owned by the logged-in user
**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/stores/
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

#### 2. Get Specific Store
**Endpoint**: `GET /api/stores/{store_id}`
**Description**: Get a specific store by its ID
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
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

#### 3. Create Store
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
POST https://kaffy-sample-project.onrender.com/api/stores/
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

#### 4. Update Store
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
PUT https://kaffy-sample-project.onrender.com/api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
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

#### 5. Delete Store
**Endpoint**: `DELETE /api/stores/{store_id}`
**Description**: Delete a store and its associated inventory
**Path Parameter**:
- `store_id` (string): ID of the store

**Example Request**:
```
DELETE https://kaffy-sample-project.onrender.com/api/stores/abf8e394-5862-4118-a09a-3b539387c9cf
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

### Medicine Management

#### 1. Get All Medicines
**Endpoint**: `GET /api/medicines/`
**Description**: Get all medicines in the logged-in user's store inventory
**Query Parameters (optional)**:
- `store_id`: string - Filter medicines by specific store ID

**Note**: If `store_id` is not provided, returns medicines from all stores owned by the authenticated user. If `store_id` is provided, validates that the user owns the specified store before returning its medicines.

**Example Request** (Get all medicines from all stores):
```
GET https://kaffy-sample-project.onrender.com/api/medicines/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Example Request** (Get medicines from specific store):
```
GET https://kaffy-sample-project.onrender.com/api/medicines/?store_id=abf8e394-5862-4118-a09a-3b539387c9cf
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

#### 2. Get Specific Medicine
**Endpoint**: `GET /api/medicines/{medicine_id}`
**Description**: Get a specific medicine by its ID
**Path Parameter**:
- `medicine_id` (string): ID of the medicine

**Example Request**:
```
GET https://kaffy-sample-project.onrender.com/api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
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

#### 3. Create Medicine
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
POST https://kaffy-sample-project.onrender.com/api/medicines/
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

#### 4. Update Medicine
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
PUT https://kaffy-sample-project.onrender.com/api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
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

#### 5. Delete Medicine
**Endpoint**: `DELETE /api/medicines/{medicine_id}`
**Description**: Delete a medicine from the inventory
**Path Parameter**:
- `medicine_id` (string): ID of the medicine

**Example Request**:
```
DELETE https://kaffy-sample-project.onrender.com/api/medicines/ad87ff65-7d4b-43d7-a4e0-8dd381d9de7b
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

## Data Formats and Validation

1. **Location Coordinates**: Stored as separate [lat](file://d:\kaffy_project_3\app\models\store_model.py#L10-L10) (latitude) and `long` (longitude) float values
2. **Location Metadata**: An array of strings providing location details (e.g., ["City", "State", "Country", "Postal Code"])
3. **Prices**: Numeric float values
4. **Stock Quantities**: Integer values
5. **IDs**: UUID strings
6. **Email Validation**: Basic email format validation is performed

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

## Recommended Frontend Features

1. **Public User Interface**:
   - Medicine search with location detection
   - Store locator with radius filtering (25km, 30km, etc.)
   - Store details view with inventory display

2. **Store Owner Dashboard**:
   - Authentication (signup/login)
   - Store management (create, read, update, delete)
   - Medicine inventory management (create, read, update, delete)
   - Store location management with metadata
   - Multi-store support with store selection for medicine operations

3. **Location Services**:
   - Browser geolocation API integration
   - Manual location input as fallback
   - Radius-based filtering options (10km, 25km, 30km, 50km)

4. **User Experience**:
   - Loading states for API requests
   - Error message display
   - Form validation
   - Responsive design for mobile and desktop
   - Store selection dropdown for users with multiple stores when managing medicines