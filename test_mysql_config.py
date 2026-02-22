#!/usr/bin/env python3
"""
Test MySQL Connection Configuration
This script tests if the MySQL configuration is properly set up
"""

import os
import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import config

def test_mysql_config():
    """Test MySQL configuration without connecting to database"""
    
    print("🔧 Testing MySQL Configuration")
    print("=" * 40)
    
    # Test environment configuration
    env_config = config['development']
    database_uri = env_config.SQLALCHEMY_DATABASE_URI
    
    print(f"📊 Database URI: {database_uri}")
    
    # Check if MySQL URI format is correct
    if database_uri.startswith('mysql+pymysql://'):
        print("✅ MySQL URI format is correct")
    else:
        print("❌ Database URI should start with 'mysql+pymysql://'")
        return False
    
    # Check for placeholder values
    if 'username:password' in database_uri:
        print("⚠️  Warning: Database URI contains placeholder credentials")
        print("   Please update your .env file with actual MySQL credentials")
        return False
    
    return True

def test_app_creation():
    """Test if Flask app can be created with MySQL config"""
    
    print("\n🏗️  Testing Flask App Creation")
    print("-" * 40)
    
    try:
        app = Flask(__name__)
        app.config.from_object(config['development'])
        
        db = SQLAlchemy()
        db.init_app(app)
        
        print("✅ Flask app created successfully")
        print("✅ SQLAlchemy configured successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error creating Flask app: {e}")
        return False

def main():
    print("MySQL Configuration Test for ADMS Expense Tracker")
    print("=" * 55)
    print()
    
    # Test configuration
    config_ok = test_mysql_config()
    app_ok = test_app_creation()
    
    print("\n📋 Test Summary")
    print("=" * 20)
    
    if config_ok and app_ok:
        print("✅ All tests passed!")
        print("\n🚀 Ready to proceed with database setup:")
        print("1. Run: python setup_mysql.py  (to create databases)")
        print("2. Run: flask db init")
        print("3. Run: flask db migrate -m 'Initial migration'")
        print("4. Run: flask db upgrade")
        print("5. Run: flask run")
        return 0
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
