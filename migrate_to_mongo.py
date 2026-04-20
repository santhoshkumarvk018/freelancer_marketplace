import os
import django
import json
from django.core.serializers import serialize
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.apps import apps

# MongoDB Connection
MONGO_URI = os.getenv('MONGODB_URI')
client = MongoClient(MONGO_URI)
db = client['freelancehub_db']

def migrate_data():
    print("[INFO] Starting Data Migration to MongoDB Atlas...")
    
    # List of apps to migrate
    target_apps = ['auth', 'jobs', 'bids', 'chat', 'payments', 'reviews', 'notifications']
    
    for app_label in target_apps:
        try:
            app_config = apps.get_app_config(app_label)
        except LookupError:
            print(f"[SKIP] App {app_label} not found.")
            continue
            
        models = app_config.get_models()
        
        for model in models:
            model_name = model.__name__
            collection_name = f"{app_label}_{model_name.lower()}"
            collection = db[collection_name]
            
            print(f"[TRANS] Migrating {app_label}.{model_name} -> Collection: {collection_name}")
            
            # Get all records
            queryset = model.objects.all()
            if not queryset.exists():
                print(f"  [WARN] No data found for {model_name}, skipping.")
                continue
                
            # Serialize to JSON
            data = json.loads(serialize('json', queryset))
            
            # Clean and format for MongoDB
            mongo_docs = []
            for item in data:
                doc = item['fields']
                doc['_id'] = item['pk'] # Use Django PK as Mongo _id
                mongo_docs.append(doc)
            
            # Clear existing data in collection and insert new
            collection.delete_many({})
            if mongo_docs:
                collection.insert_many(mongo_docs)
                print(f"  [SUCCESS] Successfully migrated {len(mongo_docs)} records.")

    print("\n[DONE] Migration Completed Successfully!")
    print(f"Check your cluster at: https://cloud.mongodb.com/")

if __name__ == "__main__":
    try:
        migrate_data()
    except Exception as e:
        print(f"[ERROR] Error during migration: {str(e)}")
