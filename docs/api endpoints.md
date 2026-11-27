# API Endpoint Documentation

## Create session (login)

**Endpoint:** `POST - /api/session`

**Auth: None**

Logs the user in if their credentials are correct. 

### Request parameters

| Parameter        | Type      | Constraints | Optional | Default | Purpose                                                                |
|------------------|-----------|-------------|----------|---------|------------------------------------------------------------------------|
| `username`       | `string`  | N/A         | No       | N/A     | The username or email used to log in                                   |
| `password`       | `string`  | N/A         | No       | N/A     | The password used to sign in. Not a hash                               |
| `stay_signed_in` | `boolean` | N/A         | No       | N/A     | Whether the user wants to be logged out after they close their browser |

```json
{
  "username": "johnsmith@gmail.com",
  "password": "password123",
  "stay_signed_in": true
}
```

### Responses

#### 200 (OK) - Username and password are correct

No JSON is returned, but the browser receives a signed session cookie from Flask automatically. 

```json
{
  "user_id": 2321
}
```

#### Error codes

| Code                 | Reason                              |
|----------------------|-------------------------------------|
| `400` (Bad request)  | Parameters are malformed or missing |
| `401` (Unauthorized) | Username or password incorrect      |



## Register

**Endpoint:** `POST - /api/accounts`

**Auth:** None

Creates a normal customer account. Admin accounts are created using `uv run flask add-admin <username> <password>` (not yet implemented)

### Request parameters

| Parameter  | Type     | Constraints                                                                                                                         | Optional | Default | Purpose                                      |
|------------|----------|-------------------------------------------------------------------------------------------------------------------------------------|----------|---------|----------------------------------------------|
| `username` | `string` | Must be longer than 3 characters. Must be in the valid email format. Cannot contain strange characters (Cc, Cf, Cs, Co, Cn, Zl, Zp) | No       | N/A     | The username or email of the created account |
| `password` | `string` | Must be longer than 5 characters. Cannot contain strange characters (Cc, Cf, Cs, Co, Cn, Zl, Zp)                                    | No       | N/A     | The password of the created account          |

```json
{
  "username": "johnsmith@gmail.com",
  "password": "password123"
}
```

### Responses

#### 200 (OK) - Account created successfully

No JSON is returned, but the browser receives a signed session cookie from Flask automatically. 

#### Error codes

| Code                | Reason                                       |
|---------------------|----------------------------------------------|
| `400` (Bad request) | Parameters are malformed or missing          |
| `409` (Conflict)    | An account with this username already exists |


## Get db file

**Endpoint:** `GET /api/file`

**Auth:** None

Gets a file from the database

### Request parameters

| Parameter | Type | Constraints | Optional | Default | Purpose                      |
|-----------|------|-------------|----------|---------|------------------------------|
| id        | str  | `string`    | No       | N/A     | The ID of the requested file |

### Responses

#### 200 (OK) - File has been found

A file is returned. 

#### Error codes

| Code                | Reason                              |
|---------------------|-------------------------------------|
| `400` (Bad request) | Parameters are malformed or missing |
| `404` (Not found)   | A file with that ID does not exist  |