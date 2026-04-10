
# Usage

1. Create .env at root
```
HOST_IP=localhost
JWT_ALGORITHM=HS256
JWT_SECRET_KEY=SOME_SECRET_KEY
```

2. Start container
```bash
podman compose -p api up
```

3. Migrate database
```bash
podman exec -it api uv run alembic upgrade head
```

4. Open HOST-IP:8000/docs to see API documentation
5. Use any API Client (Postman, Posting, etc) to see how JWT Token works
