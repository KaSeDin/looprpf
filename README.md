



# looprpf

Install docker and run this command to get the full setup of project 

```sh
docker compose up --build -d
```


Run the frontend and backend test suites from the repository root with:

```sh
npm test
```

Install the Playwright browser once before running the end-to-end suite:

```sh
cd frontend && npx playwright install chromium
```

