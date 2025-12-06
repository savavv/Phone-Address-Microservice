# Phone-Address Microservice

FastAPI + Redis service to store phone → address mappings.

## Features
- Create mapping (POST /phones)
- Get mapping (GET /phones/{phone})
- Update mapping (PUT /phones/{phone})
- Delete mapping (DELETE /phones/{phone})

## Run
`docker compose up --build`