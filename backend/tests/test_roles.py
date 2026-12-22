import unittest
from uuid import UUID, uuid4

from fastapi.testclient import TestClient

from components.config import settings

if settings.test_database_url is None or settings.test_jwt_secret_key is None:
    raise RuntimeError(
        "Set TEST_DATABASE_URL and TEST_JWT_SECRET_KEY before running role tests"
    )

settings.database_url = settings.test_database_url
settings.jwt_secret_key = settings.test_jwt_secret_key

from components.base import Base
from components.bcrypt import hash_password
from components.db import get_database
from main import app
from roles.role import Role
from users.user import User


class RoleEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database = get_database()
        Base.metadata.create_all(cls.database.engine)

        cls.user_id = uuid4()
        cls.user_role_id = uuid4()
        cls.email = f"roles-{uuid4().hex}@example.com"
        cls.password = "test-password"
        cls.user_role_name = f"TEST_USER_{uuid4().hex[:8].upper()}"
        cls.created_role_ids = set()

        with cls.database.session() as db:
            db.add(Role(id=cls.user_role_id, name=cls.user_role_name))
            db.flush()
            db.add(
                User(
                    id=cls.user_id,
                    name="Test Roles User",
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
                for role_id in cls.created_role_ids:
                    role = db.get(Role, role_id)
                    if role is not None:
                        db.delete(role)
                db.flush()

                user = db.get(User, cls.user_id)
                if user is not None:
                    db.delete(user)
                    db.flush()

                user_role = db.get(Role, cls.user_role_id)
                if user_role is not None:
                    db.delete(user_role)
                    db.flush()
        finally:
            cls.database.dispose()
            get_database.cache_clear()

    def create_role(self, name):
        response = self.client.post(
            "/api/roles/",
            headers=self.auth_headers,
            json={"name": name},
        )
        if response.status_code == 201:
            self.created_role_ids.add(UUID(response.json()["id"]))
        return response

    def test_role_creation_succeeds(self):
        role_name = f"TEST_ROLE_{uuid4().hex[:8].upper()}"

        response = self.create_role(role_name)

        self.assertEqual(response.status_code, 201)
        payload = response.json()
        self.assertEqual(payload["name"], role_name)
        self.assertTrue(payload["is_active"])
        self.assertIsNone(payload["created_by"])

    def test_duplicate_role_creation_returns_conflict(self):
        role_name = f"TEST_DUPLICATE_{uuid4().hex[:8].upper()}"
        first_response = self.create_role(role_name)
        self.assertEqual(first_response.status_code, 201)

        duplicate_response = self.create_role(role_name)

        self.assertEqual(duplicate_response.status_code, 409)
        self.assertEqual(
            duplicate_response.json(),
            {
                "error": "role_elready_exist",
                "detail": "The given role already exists",
            },
        )

    def test_role_deletion_succeeds(self):
        role_name = f"TEST_DELETE_{uuid4().hex[:8].upper()}"
        create_response = self.create_role(role_name)
        self.assertEqual(create_response.status_code, 201)
        role_id = create_response.json()["id"]

        delete_response = self.client.delete(
            f"/api/roles/{role_id}",
            headers=self.auth_headers,
        )
        lookup_response = self.client.get(
            f"/api/roles/{role_id}",
            headers=self.auth_headers,
        )

        self.assertEqual(delete_response.status_code, 204)
        self.assertEqual(lookup_response.status_code, 404)
        self.assertEqual(
            lookup_response.json(),
            {"error": "role_does_not_exist", "detail": "Role not found"},
        )
