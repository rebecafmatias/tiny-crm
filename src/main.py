from core.database import init_db
from seeds.companies import seed_companies
from seeds.contacts import seed_contacts
from seeds.interactions import seed_interactions

def main():
    print("Initializing database...")
    init_db()
    print("Tables created successfully!")

    print("\n Seeding companies...")
    seed_companies()

    print("\n Seeding contacts...")
    seed_contacts()

    print("\n Seeding interactions...")
    seed_interactions()
    
    print("\n All data seeded successfully!")

if __name__ == "__main__":
    main()