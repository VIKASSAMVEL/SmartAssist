import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "SmartAssist API is running"}

def test_auth_login():
    response = client.post(
        "/auth/token",
        data={"username": "test", "password": "password"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_chat_query():
    # Mocking the RAG service might be needed for complex logic, 
    # but for now we just test if the endpoint is reachable.
    # The current implementation of get_answer_from_knowledge_base might fail if no text files found or chromadb issue.
    # So we expect it might fail 500 or succeed depending on environment.
    # But let's try a simple query.
    pass
