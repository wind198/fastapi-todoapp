#!/usr/bin/env python3
"""
Test script to verify async SQLAlchemy setup
"""
import asyncio
from sqlalchemy import select
from app.core.database import AsyncSessionLocal, engine
from app.auth.models import User

async def test_async_db():
    """Test basic async database operations"""
    print("Testing async database connection...")
    
    # Test connection
    async with engine.begin() as conn:
        result = await conn.execute(select(1))
        print(f"Database connection test: {result.scalar()}")
    
    # Test session
    async with AsyncSessionLocal() as session:
        # Test a simple query
        result = await session.execute(select(User).limit(1))
        users = result.scalars().all()
        print(f"Found {len(users)} users in database")
    
    print("Async database test completed successfully!")

if __name__ == "__main__":
    asyncio.run(test_async_db())
