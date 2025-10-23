import asyncio
import json
import time
from api_client_async import create_session, stream_response
from grader import grade_response
from dotenv import load_dotenv
import os
from loguru import logger
from verify_jwt import is_jwt_valid
CONCURRENCY = 30  # change as needed
SEM = asyncio.Semaphore(CONCURRENCY)
JWT_TOKEN = os.environ.get("JWT_COOKIE")
async def run_test(test):
    async with SEM:
        start = time.time()
        # try:
        session_id = await create_session(test["prompt"])
        logger.info(f"session created {session_id}")
        raw = await stream_response(session_id)

        duration = time.time() - start
        logger.info("starting grading ")
        grade = await grade_response(test["prompt"], raw, test["expected_output"])
        # print(grade)
        return {
            "name": test["name"],
            "prompt": test["prompt"],
            "response": raw["message"],
            "response_time": raw["response_time"],
            "grade": grade
        }
        # except Exception as e:
        #     return {"name": test.get("name"), "error": str(e)}

async def main():
    logger.info("Starting the main function...")

    if not is_jwt_valid("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InBhdmFuLnByYXNhZEBjcHJpbWUuY29tIiwidXNlcklkIjoiNjhmMzZiNDkxOTE2MDM4MDhkMGExNDI1IiwiaWF0IjoxNzYxMjE5NDU3LCJleHAiOjE3NjEyMjIxNTd9.RNGwnPkEPMRPT5oJ51kdi1a1TWiq2f4pAu1FETFtSWg"):
        
        print("the jwt has expired")
        return
    else: 
        print("jwt is valid")
    with open("2.test_cases.json", "r", encoding="utf-8") as f:
        tests = json.load(f)

    tasks = [asyncio.create_task(run_test(t)) for t in tests]
    results = await asyncio.gather(*tasks)
    with open("results_async.json", "w") as f:
        json.dump(results, f, indent=2)
    print("Saved results_async.json")

if __name__ == "__main__":
    asyncio.run(main())
