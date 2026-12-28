import asyncio
from getpass import getpass
from sqlmodel.ext.asyncio.session import AsyncSession
from app.model.call import User, UserRoles
from app.db.db_conn import engine
from app.repo.user import UserRepository
from app.core.security import hash_password

async def create_admin():

    name = input("Type your name: ")
    email = input("Type your email: ")
    pwd = getpass("Type your password: ")

    async with AsyncSession(engine) as session:

        repo = UserRepository(session)

        existing_adm = await repo.get_user_admin()
        
        if existing_adm:
            print("An administrator already exists.")
            return

        existing_user = await repo.get_by_email(email)

        if existing_user:
            print("An user already exists.")
            return

        hashed_password = hash_password(pwd)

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