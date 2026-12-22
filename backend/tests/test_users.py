import unittest
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
from sqlalchemy import select

from components.config import settings

if settings.test_database_url is None or settings.test_jwt_secret_key is None:
    raise RuntimeError(
        "Set TEST_DATABASE_URL and TEST_JWT_SECRET_KEY before running user tests"
    )

settings.database_url = settings.test_database_url
settings.jwt_secret_key = settings.test_jwt_secret_key

from components.base import Base
from components.bcrypt import hash_password
from components.db import get_database
from main import app
from roles.role import Role
from users.user import User


class UserEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database = get_database()
        Base.metadata.create_all(cls.database.engine)

        cls.user_id = uuid4()
        cls.email = f"user-tests-{uuid4().hex}@example.com"
        cls.password = "test-password"
        cls.created_user_ids = {cls.user_id}
        cls.created_default_role = False

        with cls.database.session() as db:
            user_role = db.scalar(
                select(Role).where(
                    Role.name == "USER",
                    Role.is_active.is_(True),
                )
            )
            if user_role is None:
                user_role = Role(name="TEST_USER")
                db.add(user_role)
                db.flush()
                cls.created_default_role = True
            cls.user_role_id = user_role.id

            db.add(
                User(
                    id=cls.user_id,
                    name="User Test Account",
                    email=cls.email,
                    password_hash=hash_password(cls.password),
                    role_id=cls.user_role_id,
                )
            )

        cls.client = TestClient(app)
        cls.client.__enter__()
        cls.login_response = cls.client.post(
            "/api/auth/login",
            json={"email": cls.email, "password": cls.password},
        )
        cls.auth_headers = {
            "Authorization": (
                f"Bearer {cls.login_response.json()['accesstoken']}"
            )
        }

    @classmethod
    def tearDownClass(cls):
        try:
            cls.client.__exit__(None, None, None)
            with cls.database.session() as db:
                for user_id in cls.created_user_ids:
                    user = db.get(User, user_id)
                    if user is not None:
                        db.delete(user)
                db.flush()

                if cls.created_default_role:
                    user_role = db.get(Role, cls.user_role_id)
                    if user_role is not None:
                        db.delete(user_role)
                        db.flush()
        finally:
            cls.database.dispose()
            get_database.cache_clear()

    def user_payload(self):
        return {
            "name": "New Test User",
            "email": f"created-{uuid4().hex}@example.com",
            "password": "created-password",
        }

    def create_user(self, payload):
        response = self.client.post(
            "/api/users/",
            headers=self.auth_headers,
            json=payload,
        )
        if response.status_code == 200:
            self.created_user_ids.add(UUID(response.json()["id"]))
        return response

    def test_user_creation_succeeds(self):
        payload = self.user_payload()

        response = self.create_user(payload)

        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertEqual(result["name"], payload["name"])
        self.assertEqual(result["email"], payload["email"])
        self.assertEqual(result["role"], "TEST_USER")
        self.assertNotIn("password", result)

    def test_duplicate_user_creation_returns_conflict(self):
        payload = self.user_payload()
        first_response = self.create_user(payload)
        self.assertEqual(first_response.status_code, 200)

        duplicate_response = self.create_user(payload)

        self.assertEqual(duplicate_response.status_code, 409)
        self.assertEqual(
            duplicate_response.json(),
            {
                "error": "user_already_exist",
                "detail": "The given email already exists",
            },
        )

    def test_malformed_user_creation_body_returns_unprocessable(self):
        response = self.client.post(
            "/api/users/",
            headers={
                **self.auth_headers,
                "Content-Type": "application/json",
            },
            content='{"name": "Malformed User",',
        )

        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()["error"], "unprocessable_content")
        self.assertTrue(response.json()["detail"])

    def test_user_deletion_and_lookup(self):
        payload = self.user_payload()
        create_response = self.create_user(payload)
        self.assertEqual(create_response.status_code, 200)

        login_response = self.client.post(
            "/api/auth/login",
            json={"email": payload["email"], "password": payload["password"]},
        )
        self.assertEqual(login_response.status_code, 200)
        user_headers = {
            "Authorization": (
                f"Bearer {login_response.json()['accesstoken']}"
            )
        }

        delete_response = self.client.delete(
            "/api/users/",
            headers=user_headers,
        )
        lookup_response = self.client.get(
            "/api/users/",
            headers=user_headers,
        )

        self.assertEqual(delete_response.status_code, 200)
        self.assertEqual(lookup_response.status_code, 404)
        self.assertEqual(
            lookup_response.json(),
            {"error": "user_does_not_exist", "detail": "User not found"},
        )

    def test_get_user_returns_authenticated_user(self):
        self.assertEqual(self.login_response.status_code, 200)

        response = self.client.get(
            "/api/users/",
            headers=self.auth_headers,
        )

        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertEqual(result["id"], str(self.user_id))
        self.assertEqual(result["name"], "User Test Account")
        self.assertEqual(result["email"], self.email)
        self.assertEqual(result["role"], "TEST_USER")
        self.assertNotIn("password", result)
