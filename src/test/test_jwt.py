from agent.src.utils.jwt_utils import encode_jwt, verify_jwt
import pytest



def test_encode_jwt() -> None:
    payload = {"user_id": 1, "username": "testuser"}
    token = encode_jwt(payload)
    print(f"token: {token}")
    assert token is not None
    
