# API Endpoint Documentation

## Create session (login)

**Endpoint:** `POST /api/session`
**Auth: None**

### Request parameters

| Parameter        | Type      | Optional | Default | Purpose                                                                |
|------------------|-----------|----------|---------|------------------------------------------------------------------------|
| `username`       | `string`  | No       | N/A     | The username or email used to log in                                   |
| `password`       | `string`  | No       | N/A     | The password used to sign in. Not a hash                               |
| `stay_signed_in` | `boolean` | No       | N/A     | Whether the user wants to be logged out after they close their browser |

```json
{
  "username": "johnsmith@gmail.com",
  "password": "password123",
  "stay_signed_in": true
}
```

### Responses

#### 200 (OK) - Username and password are correct

No JSON is returned, but Flask signs a session cookie and hands it to the browser automatically

#### Error codes

| Code                | Reason                         |
|---------------------|--------------------------------|
| 401 (Unauthorized)  | Username or password incorrect |