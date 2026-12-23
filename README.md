# LoopRPF

## Start the full stack

```sh
docker compose up --build -d
```

## Stop the full stack

```sh
docker compose down
```

## Install the Playwright browser

```sh
cd frontend
npx playwright install chromium
cd ..
```

## Run all tests

```sh
npm test
```

## Run individual test suites

Run `npm run test:backend` for backend tests and `npm run test:e2e` for the
frontend Playwright tests.


mark-v2