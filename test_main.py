import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool

# Import fix: Agar test_main.py aur main.py aik hi folder mein hain
from main import app, get_session, Task 

# Test Database setup
sqlite_url = "sqlite://"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False}, poolclass=StaticPool)

def override_get_session():
    with Session(engine) as session:
        yield session

app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)

@pytest.fixture(name="session", autouse=True)
def session_fixture():
    SQLModel.metadata.create_all(engine)
    yield
    SQLModel.metadata.drop_all(engine)

# Aik simple test check karne ke liye
def test_read_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "SmartGrade API is running smoothly!"}

def test_create_task():
    response = client.post("/tasks/", json={"title": "Test Task", "priority": "High"})
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"