use shop_mongo;

// READ: все заказы Alice с суммой заказа.
db.orders.aggregate([
  {
    $lookup: {
      from: "users",
      localField: "user_id",
      foreignField: "_id",
      as: "user_info"
    }
  },
  { $unwind: "$user_info" },
  { $match: { "user_info.email": "alice@example.com" } },
  {
    $addFields: {
      total_amount: {
        $sum: {
          $map: {
            input: "$items",
            as: "item",
            in: { $multiply: ["$$item.quantity", "$$item.price"] }
          }
        }
      }
    }
  },
  {
    $project: {
      _id: 1,
      order_date: 1,
      status: 1,
      "user_info.full_name": 1,
      total_amount: 1
    }
  }
]);

// UPDATE: добавить скидку заказам дороже 80000 рублей.
db.orders.aggregate([
  {
    $addFields: {
      total_amount: {
        $sum: {
          $map: {
            input: "$items",
            as: "item",
            in: { $multiply: ["$$item.quantity", "$$item.price"] }
          }
        }
      }
    }
  },
  { $match: { total_amount: { $gt: 80000 } } },
  { $project: { _id: 1 } }
]).forEach((order) => {
  db.orders.updateOne({ _id: order._id }, { $set: { discount: 10 } });
});

// DELETE: удалить отмененные заказы старше 30 дней.
const thirtyDaysAgo = new Date();
thirtyDaysAgo.setDate(thirtyDaysAgo.getDate() - 30);

db.orders.deleteMany({
  status: "cancelled",
  order_date: { $lt: thirtyDaysAgo }
});

// Отчет по категориям товаров.
db.orders.aggregate([
  { $unwind: "$items" },
  {
    $lookup: {
      from: "products",
      localField: "items.product_id",
      foreignField: "_id",
      as: "product_info"
    }
  },
  { $unwind: "$product_info" },
  {
    $group: {
      _id: "$product_info.category",
      total_sold: { $sum: "$items.quantity" },
      total_revenue: { $sum: { $multiply: ["$items.quantity", "$items.price"] } },
      avg_sale_price: { $avg: "$items.price" }
    }
  },
  { $sort: { total_revenue: -1 } },
  {
    $project: {
      _id: 0,
      category: "$_id",
      total_sold: 1,
      total_revenue: 1,
      avg_sale_price: { $round: ["$avg_sale_price", 2] }
    }
  }
]);

