import asyncio
from getpass import getpass
from sqlmodel.ext.asyncio.session import AsyncSession
from app.model.call import User, UserRoles
from app.schema.user import UserCreate
from app.db.db_conn import engine
from app.repo.user import UserRepository
from app.core.security import hash_password
from pydantic import ValidationError

async def create_admin():

    name = input("Type your name: ")
    email = input("Type your email: ")
    pwd = getpass("Type your password: ")
    confirm_pwd = getpass("Retype your password: ")

    if pwd != confirm_pwd:
        print("password dont match")
        return

    try:

        data = UserCreate(
            name=name,
            email=email,
            password=pwd
        )

    except ValidationError as e:
        print(f"Validation data error: {e}")

    async with AsyncSession(engine) as session:

        repo = UserRepository(session)

        existing_adm = await repo.get_user_admin()
        
        if existing_adm:
            print("An administrator already exists.")
            return

        existing_user = await repo.get_by_email(data.email)

        if existing_user:
            print("An user already exists.")
            return

        hashed_password = hash_password(data.password)

        admin = User(
            name=name,
            email=email,
            hashed_password=hashed_password,
            role=UserRoles.ADMIN
        )

        await repo.create_user(admin)

        print("Administrator created with success")

if __name__ == "__main__":
    asyncio.run(create_admin())