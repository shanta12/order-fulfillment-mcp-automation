## 📸 Project Preview

![Order Fulfillment Dashboard](assets/dashboard.png)

## 🏗 System Architecture

```
                ┌─────────────────────┐
                │     Streamlit UI    │
                │   (Frontend Layer)  │
                └──────────┬──────────┘
                           │ REST API
                           ▼
                ┌─────────────────────┐
                │     FastAPI App     │
                │  (Backend Engine)   │
                └──────────┬──────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
 ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
 │  Database    │  │ Label Service│  │ Email Service│
 │  (SQLite)    │  │  (File Sys)  │  │   (SMTP)     │
 └──────────────┘  └──────────────┘  └──────────────┘
```

## 🔄 Execution Flow

New Order (DB)  
↓  
API Trigger  
↓  
Shipping Portal Simulation  
↓  
Label Generation  
↓  
Email Notification  
↓  
Order Status Update  