import jwt
import time

def is_jwt_valid(token: str) -> bool:
    try:
        payload = jwt.decode(token, options={"verify_signature": False})
        # print("Payload:", payload)
        exp = payload.get("exp")
        if not exp:
            return False
        # convert milliseconds to seconds if needed
        if exp > 1e12:
            exp = exp / 1000
        return time.time() < exp
    except Exception as e:
        print("Error decoding JWT:", e)
        return False


# print(is_jwt_valid(""))