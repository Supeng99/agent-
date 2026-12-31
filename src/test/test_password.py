from agent.src.utils.password_utils import hash_password, verify_password
import pytest


def test_hash_password() -> None:

    plain_password = "123456"
    # 每次加密都不一样
    hashed_password = hash_password(plain_password)
    print(f"加密后的密码: {hashed_password}")
    assert hashed_password is not None


def test_verify_password() -> None:
    plain_password = "123456"
    hashed_password = hash_password(plain_password)
    print(f"加密后的密码: {hashed_password}")
    assert verify_password(plain_password, hashed_password)
