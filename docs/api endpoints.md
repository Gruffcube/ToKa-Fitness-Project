# API Endpoint Documentation

## Create session (login)

**Endpoint:** `POST - /login`

**Auth: None**

Logs the user in if their credentials are correct. 

### Request parameters

| Parameter        | Type      | Constraints | Optional | Default | Purpose                                                                |
|------------------|-----------|-------------|----------|---------|------------------------------------------------------------------------|
| `username`       | `string`  | N/A         | No       | N/A     | The username or email used to log in                                   |
| `password`       | `string`  | N/A         | No       | N/A     | The password used to sign in. Not a hash                               |

This is a form body. Handled by flask security too

### Responses

#### 200 (OK) - Username and password are correct

No JSON is returned, but the browser receives a signed session cookie from Flask automatically.

#### Error codes

| Code                 | Reason                              |
|----------------------|-------------------------------------|
| `400` (Bad request)  | Parameters are malformed or missing |
| `401` (Unauthorized) | Username or password incorrect      |

## Register

**Endpoint:** `POST - /register`

**Auth:** None

Creates a normal customer account. Admin accounts are created using `uv run flask add-admin <username> <password>` (not yet implemented)

### Request parameters

| Parameter  | Type     | Constraints                                                                                                                         | Optional | Default | Purpose                                      |
|------------|----------|-------------------------------------------------------------------------------------------------------------------------------------|----------|---------|----------------------------------------------|
| `username` | `string` | Must be longer than 3 characters. Must be in the valid email format. Cannot contain strange characters (Cc, Cf, Cs, Co, Cn, Zl, Zp) | No       | N/A     | The username or email of the created account |
| `password` | `string` | Must be longer than 5 characters. Cannot contain strange characters (Cc, Cf, Cs, Co, Cn, Zl, Zp)                                    | No       | N/A     | The password of the created account          |

Submitted as a form.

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


## Save video progress

**Endpoint:** `POST /api/video-progress`

**Auth:** Logged in

### Request parameters

Saves the logged-in user's video progress. 

| Parameter      | Type  | Constraints         | Optional | Default | Purpose                                          |
|----------------|-------|---------------------|----------|---------|--------------------------------------------------|
| segment_id     | int   | `integer`, positive | No       | N/A     | The id of the segment the user wants to save to. |
| video_progress | float | `float`, positive   | No       | N/A     | The current timestamp of the video.              |

### Responses

#### 200 (OK) - Updated

Nothing is returned.

#### Error codes

| Code                 | Reason                                |
|----------------------|---------------------------------------|
| `400` (Bad request)  | Parameters are malformed or missing   |
| `404` (Not found)    | A segment with that ID does not exist |
| `401` (Unauthorized) | The user is not logged in             |


## Load chats

**Endpoint:** `GET /api/channels/<channel_id>`

**Auth:** Logged in

### Request parameters

Gets messages from a channel

| Parameter  | Type | Constraints         | Optional | Default | Purpose                       |
|------------|------|---------------------|----------|---------|-------------------------------|
| channel_id | int  | `integer`, positive | No       | N/A     | The id of the channel. In url |

### Responses

#### 200 (OK) - Success

A list of messages are returned.

| Parameter     | Type     | Purpose                         |
|---------------|----------|---------------------------------|
| `content`     | `string` | The text content of the message |
| `sender_name` | `string` | The name of the sender          |
| `sender_id`   | `int`    | The id of the sender            |

```json
[
  {
    "content": "qwdqwdqd",
    "sender_name": "john",
    "sender_id": 23
  }
]
```

#### Error codes

| Code                 | Reason                                |
|----------------------|---------------------------------------|
| `400` (Bad request)  | Parameters are malformed or missing   |
| `404` (Not found)    | A channel with that ID does not exist |
| `401` (Unauthorized) | The user is not logged in             |


## Send chat

**Endpoint:** `POST /channel/<channel_id>`

**Auth:** Logged in

### Request parameters

Send a message to a channel. Submit as form. Submitted to current url so channel ID is not needed. 

| Parameter  | Type | Constraints                 | Optional | Default | Purpose                           |
|------------|------|-----------------------------|----------|---------|-----------------------------------|
| content    | str  | `string`, `0<=length<=1000` | No       | N/A     | The text content of the message   |

### Responses

#### 200 (OK) - Success

Nothing is returned.

#### Error codes

| Code                 | Reason                                |
|----------------------|---------------------------------------|
| `400` (Bad request)  | Parameters are malformed or missing   |
| `404` (Not found)    | A channel with that ID does not exist |
| `401` (Unauthorized) | The user is not logged in             |