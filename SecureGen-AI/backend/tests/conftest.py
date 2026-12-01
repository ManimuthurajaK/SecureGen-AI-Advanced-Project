import os
os.environ["DATABASE_URL"] = "sqlite:///./test_securegen.db"
os.environ["LLM_PROVIDER"] = "mock"
