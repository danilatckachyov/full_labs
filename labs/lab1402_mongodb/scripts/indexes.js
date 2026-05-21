use shop_mongo;

db.users.createIndex({ email: 1 }, { unique: true });
db.products.createIndex({ category: 1 });
db.orders.createIndex({ user_id: 1 });
db.orders.createIndex({ status: 1, order_date: -1 });
db.orders.createIndex({ "items.product_id": 1 });

db.orders.getIndexes();

