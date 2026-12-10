## **HTTP**

### *What is HTTP?*
- **H**yper **T**ext **T**ransfer **P**rotocol
- Communication between web servers & clients
- HTTP Requests / Responses
- Loading pages, form submit, Ajax calls

### *HTTP is Stateless:*
- Every request is completely **independent**.
- Similar to transactions
- Programming, Local Storage, Cookies, Sessions are used to create enhanced user experiences.

### *What is HTTPS?*
- **H**yper **T**ext **T**ransfer **P**rotocol **S**ecure
- Data sent is encrypted
- SSL/TLS
- Install certificate on web host

### *HTTP Methods:*
- **GET:** Retrieves data from the server
- **POST:** Submit data to the server
- **PUT:** Update data already on the server
- **DELETE:** Deletes data from the server

### *HTTP header fields:*
- General:
    - Request URL
    - Request Method
    - Status Code
    - Remote Address
    - Referrer Policy
- Response:
    - Server
    - Set-Cookie
    - Content-Type
    - Content-Length
    - Date
- Request:
    - Cookies
    - Accept-xxx
    - Content-Type
    - Content-Length
    - Authorization
    - User-Agent
    - Referrer

### *HTTP Status Codes:*
**1xx: Informational**\
Request received.processing
**2xx: Success**  
Successfully Received, understood and accepted\
**3xx: Redirect**<br>
Further action must be taken/redirect
**4xx: Client Error**  
Request does not have what it needs\
**5xx: Server Error**\
Server failed to fulfil an apparent valid request

```
200 - OK
201 - OK created
301 - Moved to new URL
304 - Not modified (Cached version)
400 - Bad request
401 - Unauthorized
404 - Not found
500 - Internal server error
```

### *HTTP/2:*
- A major upgrade to the web's HTTP protocol
- Major revision of HTTP
- Under the hood changes
- Respond with more data
- Reduce latency by enabling full request and response multiplexing
- Fast, efficient & secure

![http/1.1 vs http/2](http.png)