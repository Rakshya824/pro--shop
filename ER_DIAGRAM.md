# Entity Relationship Diagram

```mermaid
erDiagram
    User ||--o{ Product : "creates"
    User ||--o{ Review : "writes"
    User ||--o{ Order : "places"
    Product ||--o{ Review : "has"
    Product ||--o{ OrderItem : "included_in"
    Order ||--o{ OrderItem : "contains"
    Order ||--|| ShippingAddress : "has"

    User {
        int id PK
        string username
        string email
        string password
        boolean is_staff
        boolean is_active
    }

    Product {
        int _id PK
        string name
        string brand
        string category
        string description
        decimal rating
        int numReviews
        decimal price
        int countInStock
        datetime createdAt
        boolean isFeatured
        int user_id FK
    }

    Review {
        int _id PK
        string name
        int rating
        string comment
        datetime createdAt
        int product_id FK
        int user_id FK
    }

    Order {
        int _id PK
        string paymentMethod
        decimal taxPrice
        decimal shippingPrice
        decimal totalPrice
        boolean isPaid
        datetime paidAt
        boolean isDelivered
        datetime deliveredAt
        datetime createdAt
        int user_id FK
    }

    OrderItem {
        int _id PK
        string name
        int qty
        decimal price
        string image
        int product_id FK
        int order_id FK
    }

    ShippingAddress {
        int _id PK
        string address
        string city
        string postalCode
        string country
        decimal shippingPrice
        int order_id FK
    }
```
