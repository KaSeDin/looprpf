from uuid import uuid4

import unittest
from fastapi.testclient import TestClient
from sqlalchemy import select

from components.config import settings

if settings.test_database_url is None or settings.test_jwt_secret_key is None:
    raise RuntimeError(
        "Set TEST_DATABASE_URL and TEST_JWT_SECRET_KEY before running auth tests"
    )

settings.database_url = settings.test_database_url
settings.jwt_secret_key = settings.test_jwt_secret_key

from components.base import Base
from components.bcrypt import hash_password
from components.db import get_database
from main import app
from roles.role import Role
from users.user import User


class AuthEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database = get_database()
        Base.metadata.create_all(cls.database.engine)

        cls.user_id = uuid4()
        cls.role_id = uuid4()
        cls.email = f"auth-{uuid4().hex}@example.com"
        cls.password = "test-password"
        cls.role_name = f"TEST_{uuid4().hex[:8].upper()}"

        with cls.database.session() as db:
            db.add(Role(id=cls.role_id, name=cls.role_name))
            db.flush()
            db.add(
                User(
                    id=cls.user_id,
                    name="Test Auth User",
                    email=cls.email,
                    password_hash=hash_password(cls.password),
                    role_id=cls.role_id,
                )
            )

        cls.client = TestClient(app)
        cls.client.__enter__()
        cls.login_response = cls.client.post(
            "/api/auth/login",
            json={"email": cls.email, "password": cls.password},
        )

    @classmethod
    def tearDownClass(cls):
        try:
            cls.client.__exit__(None, None, None)
            with cls.database.session() as db:
                users = db.scalars(
                    select(User).where(User.role_id == cls.role_id)
                ).all()
                for user in users:
                    db.delete(user)
                db.flush()

                role = db.get(Role, cls.role_id)
                if role is not None:
                    db.delete(role)
                    db.flush()
        finally:
            cls.database.dispose()
            get_database.cache_clear()

    def test_login_returns_access_and_refresh_tokens(self):
        self.assertEqual(self.login_response.status_code, 200)
        payload = self.login_response.json()
        self.assertTrue(payload["accesstoken"])
        self.assertTrue(payload["refreshtoken"])

    def test_signup_creates_ans_returns_tokens(self):
        name=uuid4().hex[:20]
        email = f"auth-{name}@example.com"
        password = "test-password"
        response = self.client.post(
            "/api/auth/signup",
            json={"name":name,"email": email, "password": password, "role": self.role_name},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertTrue(payload["accesstoken"])
        self.assertTrue(payload["refreshtoken"])

        profile_response = self.client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {payload['accesstoken']}"},
        )
        self.assertEqual(profile_response.status_code, 200)
                

    def test_me_returns_authenticated_user(self):
        self.assertEqual(self.login_response.status_code, 200)
        response = self.client.get(
            "/api/auth/me",
            headers={
                "Authorization": (
                    f"Bearer {self.login_response.json()['accesstoken']}"
                )
            },
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["id"], str(self.user_id))
        self.assertEqual(payload["name"], "Test Auth User")
        self.assertEqual(payload["email"], self.email)
        self.assertEqual(payload["role"], self.role_name)
        self.assertNotIn("password", payload)

    def test_refresh_returns_new_access_token_and_refresh_token(self):
        self.assertEqual(self.login_response.status_code, 200)
        refresh_token = self.login_response.json()["refreshtoken"]

        response = self.client.get(
            "/api/auth/refresh",
            headers={"Authorization": f"Bearer {refresh_token}"},
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertTrue(payload["accesstoken"])
        self.assertEqual(payload["refreshtoken"], refresh_token)

        profile_response = self.client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {payload['accesstoken']}"},
        )
        self.assertEqual(profile_response.status_code, 200)

    def test_refresh_rejects_missing_or_non_refresh_tokens(self):
        missing_token_response = self.client.get("/api/auth/refresh")
        access_token_response = self.client.get(
            "/api/auth/refresh",
            headers={
                "Authorization": (
                    f"Bearer {self.login_response.json()['accesstoken']}"
                )
            },
        )

        self.assertEqual(missing_token_response.status_code, 401)
        self.assertEqual(access_token_response.status_code, 401)
