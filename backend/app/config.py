# Application Configuration Settings

class Config:
    # General configurations
    DEBUG = False
    TESTING = False
    SECRET_KEY = 'your_secret_key'
    DATABASE_URI = 'your_database_uri'
    
class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_URI = 'sqlite:///dev.db'
    
class TestingConfig(Config):
    TESTING = True
    DATABASE_URI = 'sqlite:///test.db'
    
class ProductionConfig(Config):
    DATABASE_URI = 'postgresql://user:password@localhost/dbname'