from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from .database import Base

def utcnow():
    return datetime.now(timezone.utc)

class SecurityEvent(Base):
    __tablename__ = "security_events"
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(80), nullable=False)
    severity = Column(String(20), default="low")
    status = Column(String(20), default="detected")
    rule_triggered = Column(String(160), default="")
    created_at = Column(DateTime(timezone=True), default=utcnow)

class EvaluationResult(Base):
    __tablename__ = "evaluation_results"
    id = Column(Integer, primary_key=True, index=True)
    evaluation_type = Column(String(80), nullable=False)
    model_name = Column(String(120), default="mock-model")
    score = Column(Float, default=0)
    result = Column(Text, default="")
    created_at = Column(DateTime(timezone=True), default=utcnow)

class ExecutionLog(Base):
    __tablename__ = "execution_logs"
    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(String(64), index=True)
    execution_type = Column(String(80))
    status = Column(String(20))
    latency = Column(Float, default=0)
    token_usage = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), default=utcnow)

class TestResult(Base):
    __tablename__ = "test_results"
    id = Column(Integer, primary_key=True, index=True)
    test_name = Column(String(160))
    test_category = Column(String(80))
    status = Column(String(20))
    error_message = Column(Text, default="")
    duration = Column(Float, default=0)
    created_at = Column(DateTime(timezone=True), default=utcnow)

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    file_type = Column(String(20))
    content = Column(Text, default="")
    status = Column(String(20), default="processed")
    created_at = Column(DateTime(timezone=True), default=utcnow)
