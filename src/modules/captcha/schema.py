from pydantic import BaseModel

class CaptchaRead(BaseModel):
    """
    验证码响应模型
    """
    key: str
    image: str


class CaptchaVerifyRequest(BaseModel):
    """
    验证码验证模型
    """
    key: str
    code: str