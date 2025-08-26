dev:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build -d

prod:
	docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d

down:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml down

restart:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml restart

test:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml  exec example-project-api pytest -v
