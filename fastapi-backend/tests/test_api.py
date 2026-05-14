"""
Tests for Enterprise AI Doc Intelligence Platform
Run: pytest tests/ -v
"""
import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.main import app
from app.database import Base, get_db

# Use SQLite in-memory for tests (no PostgreSQL needed)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSession = async_sessionmaker(test_engine, class_=AsyncSession, expire_on_commit=False)


async def override_get_db():
    async with TestSession() as session:
        yield session


app.dependency_overrides[get_db] = override_get_db


@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as c:
        yield c


@pytest_asyncio.fixture
async def auth_headers(client):
    """Register + login and return auth headers."""
    await client.post("/api/auth/register", json={
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
    })
    resp = await client.post("/api/auth/login", json={
        "email": "test@example.com",
        "password": "password123",
    })
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# ─── Auth Tests ───────────────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_root(client):
    r = await client.get("/")
    assert r.status_code == 200
    assert "name" in r.json()


@pytest.mark.asyncio
async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


@pytest.mark.asyncio
async def test_register_success(client):
    r = await client.post("/api/auth/register", json={
        "email": "new@example.com",
        "password": "securepass",
        "full_name": "New User",
    })
    assert r.status_code == 201
    assert r.json()["email"] == "new@example.com"


@pytest.mark.asyncio
async def test_register_duplicate(client):
    data = {"email": "dupe@example.com", "password": "pass1234", "full_name": "Dupe"}
    await client.post("/api/auth/register", json=data)
    r = await client.post("/api/auth/register", json=data)
    assert r.status_code == 400


@pytest.mark.asyncio
async def test_login_success(client):
    await client.post("/api/auth/register", json={
        "email": "login@example.com", "password": "pass1234", "full_name": "Login User"
    })
    r = await client.post("/api/auth/login", json={
        "email": "login@example.com", "password": "pass1234"
    })
    assert r.status_code == 200
    assert "access_token" in r.json()


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post("/api/auth/register", json={
        "email": "user@example.com", "password": "correct", "full_name": "User"
    })
    r = await client.post("/api/auth/login", json={
        "email": "user@example.com", "password": "wrong"
    })
    assert r.status_code == 401


@pytest.mark.asyncio
async def test_get_me(client, auth_headers):
    r = await client.get("/api/auth/me", headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["email"] == "test@example.com"


@pytest.mark.asyncio
async def test_get_me_no_auth(client):
    r = await client.get("/api/auth/me")
    assert r.status_code == 401


# ─── Document Tests ───────────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_list_documents_empty(client, auth_headers):
    r = await client.get("/api/documents/", headers=auth_headers)
    assert r.status_code == 200
    data = r.json()
    assert data["total"] == 0
    assert data["documents"] == []


@pytest.mark.asyncio
async def test_upload_invalid_extension(client, auth_headers):
    r = await client.post(
        "/api/documents/upload",
        headers=auth_headers,
        files={"file": ("test.exe", b"binary content", "application/octet-stream")},
    )
    assert r.status_code == 400


@pytest.mark.asyncio
async def test_query_history(client, auth_headers):
    r = await client.get("/api/query/history", headers=auth_headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)