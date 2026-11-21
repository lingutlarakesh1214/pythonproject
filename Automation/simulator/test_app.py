import pytest 
from app import app
from threading import Thread
 
@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
 
def test_get_quipment(client):
    print("task1")
    response = client.get("/api/equipment")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 2
    
    # [{"id":101,"name":"Flight","status":"Operational","type":"FCU"},
    #  {"id":102,"name":"Navigational System","status":"Operational","type":"NS"}]
    assert data[0]["id"] == 101
    assert data[0]["name"] == "Navigational System"
    assert data[0]["status"] == "Operational"
    assert data[0]["type"] == "NS"
 
 
def test_get_specific_id(client):
    print("task2")
    response =client.get("/api/equipment/102")
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, dict)
    assert data["id"] == 102
#     {
#   "id": 102,
#   "name": "Navigational System",
#   "status": "Operational",
#   "type": "NS"
# }
    assert data["name"] == "Navigational System"
    assert data["status"] == "Operational"
    assert data["type"] == "NS"

print("Creating threads")
t1 = Thread(target=test_get_quipment, args=(app.test_client(),))
t2 = Threadt2 = Thread(target=test_get_specific_id,args=(app.test_client(),))
t1.start()
t2.start()
t1.join()
t2.join()